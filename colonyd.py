"""colonyd: wakes each agent when it is due. launchd keeps it running (./colony install).

Every TICK seconds it reaps finished wakes, closes wakes whose process died, then starts agents that are
due, inside their working hours, not paused, disabled or over budget, at most MAX_RUNNING at a time. Each
agent has one next wake (its latest run's next_wake), so a wake missed while the Mac slept runs once, not
once per missed slot. An approval after a budget stop makes the agent due at once, to resume; mail sent
with wake=true to an agent with wake_on_message makes it due as soon as its min_gap allows. The STOP
file in the colony folder, or this month's cap for all agents, pauses everything.

    python3 colonyd.py                       # run in the foreground (what launchd runs)
    python3 colonyd.py install|uninstall     # or ./colony install|uninstall
"""

import os
import plistlib
import socket
import subprocess
import sys
import time
import traceback
from datetime import datetime

import colony
import dashboard
import gateway
from colony import IST, fmt

HERE = os.path.dirname(os.path.realpath(__file__))
TICK = 30  # seconds between checks
LOGS = os.path.expanduser("~/Library/Logs/colony")
LABEL = "local.colony.colonyd"
PLIST = os.path.expanduser(f"~/Library/LaunchAgents/{LABEL}.plist")
children: dict = {}  # agent name -> (Popen of its wake, when it was started)
complaints: dict = {}  # agent name -> the config error last logged, so each is logged once


def online() -> bool:
    """True when Ollama answers. A Mac just woken from sleep can take a minute to get its network back, and a
    wake started before that fails its first call and loses the whole wake."""
    try:
        socket.create_connection(("ollama.com", 443), timeout=3).close()
        return True
    except OSError:
        return False


def log(text: str) -> None:
    print(f"{fmt(datetime.now(IST))} {text}", flush=True)


def spawn(name: str):
    with open(os.path.join(LOGS, f"{name}.log"), "a") as out:
        return subprocess.Popen([sys.executable, "-u", os.path.join(HERE, "colony.py"), "wake", name],
                                stdout=out, stderr=subprocess.STDOUT, cwd=colony.ROOT)


def close_dead(name: str, run_id: int, start: datetime, why: str) -> None:
    """A wake whose process died: plain journal note, default next wake, one more failure."""
    colony.finish(name, colony.load(name), run_id, start, {}, error=why)
    log(f"{name}: {why}")


def tick(now: datetime) -> None:
    db = colony.db()
    # 1. Reap finished wakes. One that died before recording itself gets a failed run, or it would respawn every tick.
    for name, (p, spawned) in list(children.items()):
        if p.poll() is None:
            continue
        del children[name]
        log(f"{name}: wake ended (exit {p.returncode})")
        recorded = db.execute("SELECT 1 FROM runs WHERE pid = ? AND started_at >= ?", (p.pid, colony.iso(spawned)))
        if p.returncode != colony.BUSY and not recorded.fetchone():
            run_id = db.execute("INSERT INTO runs (agent, status, started_at) VALUES (?, 'running', ?)",
                                (name, colony.iso(spawned))).lastrowid
            close_dead(name, run_id, spawned,
                       f"the wake failed before starting (exit {p.returncode}); see {LOGS}/{name}.log")

    # 2. Close wakes whose process is gone: killed, crashed, Ctrl-C'd or orphaned by a daemon restart.
    for r in db.execute("SELECT * FROM runs WHERE status = 'running'").fetchall():
        if not colony.alive(r["pid"]) and r["agent"] not in colony.agents():  # a job run: no journal to write
            db.execute("UPDATE runs SET status = 'failed', ended_at = ?, error = ? WHERE id = ?",
                       (colony.iso(now), "the job process ended without finishing", r["id"]))
        elif not colony.alive(r["pid"]):
            close_dead(r["agent"], r["id"], datetime.fromisoformat(r["started_at"]),
                       "the wake process ended without finishing")

    # 3. Start what is due.
    if os.path.exists(os.path.join(colony.ROOT, "STOP")):
        return
    if why := colony.over_monthly(now):  # the global guard: nobody wakes until the owner approves more
        month = colony.periods(now)[1]
        colony.ask(None, month, colony.MONTHLY_STEP, f"All agents reached this month's "
                   f"{colony.usd(colony.monthly_cap(month))} cap. Approve {colony.usd(colony.MONTHLY_STEP)} more?")
        if complaints.get(None) != why:
            complaints[None] = why
            log(f"not waking anyone: {why}")
        return
    complaints.pop(None, None)
    ours = {p.pid for p, _ in children.values()}
    running = colony.awake()
    busy = len(children) + sum(1 for r in running if r["pid"] not in ours)  # counts manual `colony wake`s too
    for name in colony.agents():
        if busy >= colony.MAX_RUNNING:
            return
        if (name in children or any(r["agent"] == name for r in running) or colony.paused(name)
                or colony.failures(name) >= colony.MAX_FAILURES):
            continue
        try:
            cfg = colony.load(name)
        except (ValueError, OSError) as e:
            if complaints.get(name) != str(e):
                complaints[name] = str(e)
                log(f"{name}: not woken: {e}")
            continue
        complaints.pop(name, None)
        if colony.over_allowance(name, cfg, now):  # wait for an approval, or tomorrow
            continue
        last = colony.last_run(name)
        due = datetime.fromisoformat(last["next_wake"]) if last and last["next_wake"] else now  # new: wake when allowed
        if colony.resumable(name, now):  # approved after a budget stop: resume today, whatever the next wake says
            due = now
        elif cfg["wake_on_message"] and (mail := colony.wake_mail(name)):  # sent with wake=true: maybe sooner
            due = min(due, colony.earliest_wake(name, cfg, datetime.fromisoformat(mail["created_at"])))
        if due <= now and colony.next_allowed(cfg, now) == now:
            if not online():  # checked only when something is due; the next tick tries again
                if "network" not in complaints:
                    complaints["network"] = "offline"
                    log("no network yet: due wakes wait for it")
                return
            if complaints.pop("network", None):
                log("network back")
            log(f"{name}: waking, due {fmt(due)}")
            children[name] = (spawn(name), now)
            busy += 1


def main() -> None:
    os.makedirs(LOGS, exist_ok=True)
    log(f"colonyd started (pid {os.getpid()}) for {colony.ROOT}")
    try:
        dashboard.serve()
        log(f"dashboard on http://127.0.0.1:{colony.settings()['dashboard_port']}/ (./colony dashboard opens it)")
    except OSError as e:  # e.g. the port is taken: keep scheduling without the page
        log(f"dashboard not started: {e}")
    while True:
        try:
            tick(datetime.now(IST))
        except Exception:  # log and keep scheduling; launchd restarts us only if the process dies
            log("tick failed:\n" + traceback.format_exc())
        try:
            gateway.tick(datetime.now(IST), hold=bool(children or colony.awake()))
            # Waiting for Telegram button taps is the pause between ticks, so a tap is handled at once.
            gateway.poll(TICK) if gateway.creds() else time.sleep(TICK)
            complaints.pop("gateway", None)
        except Exception as e:  # e.g. offline: log each new problem once, keep scheduling
            if complaints.get("gateway") != str(e):
                complaints["gateway"] = str(e)
                log(f"gateway: {type(e).__name__}: {e}")
            time.sleep(TICK)


def install() -> None:
    os.makedirs(LOGS, exist_ok=True)
    os.makedirs(os.path.dirname(PLIST), exist_ok=True)
    with open(PLIST, "wb") as f:
        plistlib.dump({
            "Label": LABEL,
            "ProgramArguments": [sys.executable, "-u", os.path.join(HERE, "colonyd.py")],
            "WorkingDirectory": colony.ROOT,
            "RunAtLoad": True,  # start at login
            "KeepAlive": True,  # restart after a crash
            "StandardOutPath": os.path.join(LOGS, "colonyd.log"),
            "StandardErrorPath": os.path.join(LOGS, "colonyd.log"),
            # launchd's PATH is bare: put this Python first, so `python3` in agents' commands is the same one.
            "EnvironmentVariables": {"PATH": f"{os.path.dirname(sys.executable)}:/usr/bin:/bin:/usr/sbin:/sbin"},
        }, f)
    domain = f"gui/{os.getuid()}"
    subprocess.run(["launchctl", "bootout", f"{domain}/{LABEL}"], capture_output=True)  # if an old one is loaded
    for attempt in range(2):  # bootstrap right after bootout can fail once while the old job is still stopping
        if subprocess.run(["launchctl", "bootstrap", domain, PLIST]).returncode == 0:
            print(f"colonyd installed and running. Log: {LOGS}/colonyd.log")
            return
        time.sleep(2)
    sys.exit(f"launchctl bootstrap failed; the plist is at {PLIST}")


def uninstall() -> None:
    subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{LABEL}"], capture_output=True)
    if os.path.exists(PLIST):
        os.remove(PLIST)
    print("colonyd stopped and removed from launchd.")


def doctor() -> None:
    """Health check: the daemon, each agent's config and key, Telegram, the database. Prints no secrets."""
    job = subprocess.run(["launchctl", "print", f"gui/{os.getuid()}/{LABEL}"], capture_output=True, text=True)
    print("colonyd:", "running" if "state = running" in job.stdout else "not running (./colony install)")
    for name in colony.agents():
        try:
            colony.load(name)
            config = "agent.toml ok"
        except (ValueError, OSError) as e:
            config = f"agent.toml: {e}"
        key = colony.env_value("OLLAMA_KEY_" + name.upper().replace("-", "_"))
        print(f"{name}: {config}, {'key set' if key else 'no key in .env'}{', paused' if colony.paused(name) else ''}")
    if not colony.env_value("TELEGRAM_BOT_TOKEN"):
        print("Telegram: no TELEGRAM_BOT_TOKEN in .env. Create a bot with @BotFather and put its token there.")
    else:
        try:
            print(f"Telegram: bot @{gateway.call('getMe')['username']} answers.")
            if not colony.env_value("TELEGRAM_CHAT_ID"):  # colonyd isn't polling yet, so getUpdates is free
                chats = {u["message"]["chat"]["id"]: u["message"]["chat"].get("first_name", "")
                         for u in gateway.call("getUpdates") if "message" in u}
                print("  Found a chat. If it is yours, put this line in .env; colonyd reads it within a minute:\n"
                      + "\n".join(f"  TELEGRAM_CHAT_ID={chat}   ({who})" for chat, who in chats.items()) if chats
                      else "  No TELEGRAM_CHAT_ID yet: send the bot any message in Telegram, then run this again.")
            else:
                print("Telegram: TELEGRAM_CHAT_ID is set.")
        except RuntimeError as e:
            print(f"Telegram: {e}")
    runs = colony.db().execute("SELECT COUNT(*) FROM runs").fetchone()[0]
    print(f"colony.db: {runs} runs, {len(colony.pending(datetime.now(IST)))} approvals waiting")


if __name__ == "__main__":
    command = sys.argv[1:]
    if not command:
        main()
    elif command == ["install"]:
        install()
    elif command == ["uninstall"]:
        uninstall()
    elif command == ["doctor"]:
        doctor()
    else:
        sys.exit("usage: colonyd.py [install | uninstall | doctor]")
