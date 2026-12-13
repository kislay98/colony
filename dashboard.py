"""dashboard: the owner's one live page, served by colonyd on 127.0.0.1 (./colony dashboard opens it).

dashboard.html polls /api/state every few seconds and draws it. Every request needs the token: in the URL for
the page and its reads, and in the X-Token header for actions, which a page on another site can't send; the
Host check stops DNS rebinding. Actions match the CLI's: wake now, pause or resume, approve or stop a budget
approval, answer a question; and rate a report, as on Telegram. The first answer wins wherever it is given, and the gateway then edits Telegram.
"""

import json
import os
import re
import secrets
import subprocess
import sys
import threading
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, unquote, urlparse

import colony
import gateway
from colony import IST, db

HERE = os.path.dirname(os.path.realpath(__file__))
PAGE = os.path.join(HERE, "dashboard.html")
LOGS = os.path.expanduser("~/Library/Logs/colony")
STARTED = datetime.now(IST)


def minute(t: str) -> int:
    """Minutes since local midnight, for the timeline."""
    local = datetime.fromisoformat(t).astimezone(IST)
    return local.hour * 60 + local.minute


def state(now: datetime) -> dict:
    """Everything the page shows, as of now."""
    day, month = colony.periods(now)
    awake = {r["agent"]: r for r in colony.awake()}
    stopped = os.path.exists(os.path.join(colony.ROOT, "STOP"))
    asks = colony.pending(now)
    agents, rows, latest = [], [], []
    for name in colony.agents():
        try:
            cfg = colony.load(name)
        except (ValueError, OSError) as e:
            agents.append({"name": name, "state": "disabled", "purpose": f"Can't run: {e}", "error": True})
            continue
        runs = db().execute("SELECT * FROM runs WHERE agent = ? AND substr(started_at, 1, 10) = ? ORDER BY id",
                            (name, day)).fetchall()
        last, fails = colony.last_run(name), colony.failures(name)
        state = ("awake" if name in awake else "waiting" if any(a["agent"] == name for a in asks)
                 else "paused" if stopped or colony.paused(name)
                 else "disabled" if fails >= colony.MAX_FAILURES else "asleep")
        nxt = last["next_wake"] if last and state in ("asleep", "waiting") else None
        if nxt and state == "asleep":
            latest.append((nxt, name))
        bars = [{"start": minute(r["started_at"]), "end": minute(r["ended_at"] or colony.iso(now)), "status": r["status"],
                 "tip": f"{r['started_at'][11:16]}–{(r['ended_at'] or colony.iso(now))[11:16]} · {r['status']} · "
                        f"{r['calls']} calls · {colony.usd(r['cost_usd'])}"} for r in runs]
        rows.append({"name": name, "bars": bars,
                     "planned": minute(nxt) if nxt and nxt[:10] == day and nxt > colony.iso(now) else None})
        agents.append({
            "name": name, "state": state, "model": cfg["model"], "fails": fails,
            "purpose": re.split(r"(?<=[.!?])\s", cfg["purpose"].strip())[0],  # its first sentence
            "spent": colony.spent(day, name),
            "allowance": cfg["daily_allowance_usd"] + colony.STEP * colony.approved(name, day),
            "tokens": [sum(r[k] for r in runs) for k in ("input", "cached", "output")], "calls": sum(r["calls"] for r in runs),
            "since": awake[name]["started_at"] if name in awake else None,
            "last": {"at": last["started_at"], "status": last["status"],
                     "headline": last["headline"] or last["error"] or "(no headline)"} if last else None,
            "next": nxt, "unread": len(colony.unread(name)), "rated": colony.ratings(name, month),
        })
    waiting = [{"kind": "a", "id": a["id"], "title": a["question"],
                "detail": ("Approving adds $0.50 for today and resumes the wake where it stopped." if a["agent"]
                           else "Approving adds $10 to this month's cap; agents then wake as scheduled."),
                "options": [{"label": f"+{colony.usd(a['amount'])}" + (" and resume" if a["agent"] else " this month"),
                             "act": {"action": "approve", "id": a["id"]}, "primary": True},
                            {"label": "Stop for today" if a["agent"] else "Stay paused",
                             "act": {"action": "deny", "id": a["id"]}}]} for a in asks]
    waiting += [{"kind": "q", "id": q["id"], "title": f"{q['agent']} asks: {q['question']}",
                 "detail": "Your answer is saved as a rule, so it won't ask the same again.",
                 "options": [{"label": o, "act": {"action": "answer", "id": q["id"], "option": n}}
                             for n, o in enumerate(json.loads(q["options"]), 1)]}
                for q in db().execute("SELECT * FROM questions WHERE answer IS NULL ORDER BY id")]
    first = min([b["start"] for r in rows for b in r["bars"]] + [9 * 60]) // 60 * 60
    last_minute = max([b["end"] for r in rows for b in r["bars"]] + [r["planned"] or 0 for r in rows] + [20 * 60])
    peak = [minute(colony.iso(now.astimezone(timezone.utc).replace(hour=h, minute=0, second=0))) for h in colony.PEAK_UTC]
    digest = db().execute("SELECT sent_at FROM telegram WHERE kind = 'digest' AND substr(sent_at, 1, 10) = ?",
                          (day,)).fetchone()
    return {
        "now": colony.iso(now), "started": colony.iso(STARTED), "stopped": stopped,
        "today": {"spent": colony.spent(day), "allowances": sum(a.get("allowance", 0) for a in agents),
                  "month": colony.spent(month), "cap": colony.monthly_cap(month)},
        "awake": [{"name": n, "since": r["started_at"], "calls": r["calls"]} for n, r in awake.items()],
        "waiting": waiting,
        "next": {"name": min(latest)[1], "at": min(latest)[0]} if latest and not stopped else None,
        "agents": agents,
        "timeline": {"start": first, "end": -(-last_minute // 60) * 60, "rows": rows, "now": minute(colony.iso(now)),
                     "peak": peak if now.astimezone(IST).weekday() < 5 else None},
        "reports": [dict(r) for r in db().execute(
            "SELECT id, agent, text, urgent, created_at, rating, verdict, verdict_note FROM reports WHERE created_at >= ? "
            "AND agent NOT LIKE "
            "'job-%' ORDER BY id DESC", (colony.iso(now - timedelta(days=colony.TOLD_DAYS)),))],
        "messages": [dict(m) | {"body": None} for m in db().execute(
            "SELECT * FROM messages WHERE substr(created_at, 1, 10) = ? ORDER BY id", (day,))],
        "closed": db().execute("SELECT COUNT(*) FROM closed_threads WHERE substr(closed_at, 1, 10) = ?",
                               (day,)).fetchone()[0],
        "days": [{"day": d.strftime("%a"), "date": d.isoformat(), "spent": colony.spent(d.isoformat())}
                 for d in (now.astimezone(IST).date() - timedelta(days=n) for n in range(6, -1, -1))],
        "telegram": {"on": bool(gateway.creds()), "digest": digest["sent_at"] if digest else None,
                     "interruptions": db().execute("SELECT COUNT(*) FROM telegram WHERE kind = 'interruption' AND "
                                                   "substr(sent_at, 1, 10) = ?", (day,)).fetchone()[0],
                     "max": colony.settings()["max_interruptions_per_day"],
                     "digest_time": colony.settings()["digest_time"]},
    }


MAX_FILE = 500_000  # bytes of one workspace file the page shows


def workspace(name: str) -> str:
    colony.load(name)  # a real agent, and a safe name
    return os.path.realpath(os.path.join(colony.ROOT, "agents", name, "workspace"))


def files(name: str) -> list:
    """The agent's workspace: what it has made. Newest first."""
    root, found = workspace(name), []
    for folder, _, names in os.walk(root):
        for n in names:
            full = os.path.join(folder, n)
            found.append({"path": os.path.relpath(full, root), "size": os.path.getsize(full),
                          "modified": colony.iso(datetime.fromtimestamp(os.path.getmtime(full), IST))})
    return sorted(found, key=lambda f: f["modified"], reverse=True)[:100]


def read(name: str, path: str) -> dict:
    """One text file from the agent's workspace, read-only. Nothing outside it, and no keys."""
    root = workspace(name)
    full = os.path.realpath(os.path.join(root, path))  # follows .. and symlinks, so neither leads out
    if os.path.commonpath([root, full]) != root or colony._secret(full) or not os.path.isfile(full):
        raise ValueError(f"{path} is not a file in {name}'s workspace")
    with open(full, "rb") as f:
        data = f.read(MAX_FILE + 1)
    if b"\0" in data[:1024]:
        raise ValueError(f"{path} isn't text")
    text = data[:MAX_FILE].decode("utf-8", "replace")
    return {"path": os.path.relpath(full, root), "text": text + ("\n…" if len(data) > MAX_FILE else "")}


def agent(name: str) -> dict:
    """The detail drawer: the workspace's files, the journal, recent runs and the mailbox."""
    path = os.path.join(colony.ROOT, "agents", name, "journal.md")
    found = files(name)
    journal = open(path).read() if os.path.exists(path) else ""
    return {
        "name": name, "journal": journal[-30_000:], "files": found,
        "runs": [dict(r) for r in db().execute("SELECT * FROM runs WHERE agent = ? ORDER BY id DESC LIMIT 20", (name,))],
        "mail": [dict(m) for m in db().execute("SELECT * FROM messages WHERE sender = ? OR recipient = ? "
                                               "ORDER BY id DESC LIMIT 30", (name, name))],
    }


def thread(thread_id: int) -> list:
    return [dict(m) for m in db().execute("SELECT * FROM messages WHERE thread_id = ? ORDER BY id", (thread_id,))]


def spawn(name: str) -> None:
    """Start `colony wake <name>` now, as the CLI would, logging where colonyd logs."""
    os.makedirs(LOGS, exist_ok=True)
    with open(os.path.join(LOGS, f"{name}.log"), "a") as out:
        p = subprocess.Popen([sys.executable, "-u", os.path.join(HERE, "colony.py"), "wake", name],
                             stdout=out, stderr=subprocess.STDOUT, cwd=colony.ROOT)
    threading.Thread(target=p.wait, daemon=True).start()  # reap it, or a finished wake would look alive


def act(body: dict) -> str:
    """One button on the page. Returns what the page tells the owner, and logs it with colonyd's log."""
    reply = do(body)
    print(f"{colony.fmt(datetime.now(IST))} dashboard: {json.dumps(body)} -> {reply}", flush=True)
    return reply


def do(body: dict) -> str:
    action = body.get("action")
    if action in ("approve", "deny"):
        won, row = colony.answer(int(body["id"]), action == "approve", via="dashboard")
        outcome = "Approved" if row["answer"] == "approve" else "Stopped"
        return f"{outcome}." if won else f"Already answered: {outcome.lower()} ({gateway.decided_how(row)})."
    if action == "answer":
        won, row = colony.answer_question(int(body["id"]), int(body["option"]), via="dashboard")
        return (f"Answered: {row['answer']}. It goes to {row['agent']}'s mailbox." if won
                else f"Already answered: {row['answer']} ({gateway.decided_how(row)}).")
    if action == "rate":
        row = colony.rate(int(body["id"]), int(body["rating"]), via="dashboard")
        return f"Rated {'useful' if row['rating'] == 1 else 'not useful'}. {row['agent']} sees it at its next wake."
    if action in ("pause", "resume"):
        colony.set_paused(body["agent"], action == "pause")
        who = "Every agent" if body["agent"] == "all" else body["agent"]
        return f"{who} {'paused' if action == 'pause' else 'resumed'}."
    if action == "wake":
        name, running = body["agent"], colony.awake()
        colony.load(name)
        if any(r["agent"] == name for r in running):
            return f"{name} is already awake."
        if len(running) >= colony.MAX_RUNNING:
            return f"{colony.MAX_RUNNING} agents are already awake; try again when one has finished."
        spawn(name)
        return f"Waking {name} now."
    raise ValueError(f"unknown action {action!r}")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):  # colonyd's log stays about agents
        pass

    def allowed(self, given) -> bool:
        host = self.headers.get("Host", "").rsplit(":", 1)[0]
        token = parse_qs(urlparse(colony.dashboard_url()).query)["t"][0]
        return host in ("127.0.0.1", "localhost") and secrets.compare_digest((given or "").encode(), token.encode())

    def reply(self, code: int, body, ctype: str = "application/json") -> None:
        data = (body if isinstance(body, str) else json.dumps(body)).encode()
        self.send_response(code)
        for header, value in (("Content-Type", ctype), ("Content-Length", str(len(data))), ("Cache-Control", "no-store"),
                              ("Referrer-Policy", "no-referrer"),  # the URL holds the token
                              ("Content-Security-Policy", "frame-ancestors 'none'")):
            self.send_header(header, value)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if not self.allowed(parse_qs(url.query).get("t", [""])[0]):
            return self.reply(403, {"error": "forbidden"})
        try:
            if url.path == "/":
                with open(PAGE) as f:
                    return self.reply(200, f.read(), "text/html; charset=utf-8")
            if url.path == "/api/state":
                return self.reply(200, state(datetime.now(IST)))
            if url.path.startswith("/api/agent/"):
                return self.reply(200, agent(unquote(url.path.removeprefix("/api/agent/"))))
            if url.path.startswith("/api/file/"):
                where = parse_qs(url.query).get("path", [""])[0]
                return self.reply(200, read(unquote(url.path.removeprefix("/api/file/")), where))
            if url.path.startswith("/api/thread/"):
                return self.reply(200, thread(int(url.path.removeprefix("/api/thread/"))))
            self.reply(404, {"error": "not found"})
        except (ValueError, OSError) as e:
            self.reply(400, {"error": str(e)})

    def do_POST(self):
        if not self.allowed(self.headers.get("X-Token")):
            return self.reply(403, {"error": "forbidden"})
        if urlparse(self.path).path != "/api/act":
            return self.reply(404, {"error": "not found"})
        try:
            size = int(self.headers.get("Content-Length") or 0)
            body = json.loads(self.rfile.read(min(size, 10_000)) or b"{}")
            self.reply(200, {"message": act(body)})
        except (ValueError, KeyError, TypeError, OSError) as e:
            self.reply(400, {"error": str(e)})


def serve(port=None) -> HTTPServer:
    """Serve the dashboard from a background thread; colonyd calls this once at start."""
    server = HTTPServer(("127.0.0.1", port if port is not None else colony.settings()["dashboard_port"]), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server
