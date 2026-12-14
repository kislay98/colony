"""gateway: the one channel to the owner, a Telegram bot kept quiet. colonyd calls tick() and poll().

What reaches the owner:
- One digest a day (weekdays at digest_time): what each agent achieved since the last digest, spend against
  allowances and the month's cap, failures and closed threads, next wakes, reports, and everything still
  waiting for an answer, each with its one-tap buttons.
- At most max_interruptions_per_day other messages, for all agents together, only for budget approvals, urgent
  reports and questions that block an agent's job. Nothing interrupts in quiet hours or at weekends, except
  budget approvals if budget_approvals_in_quiet_hours. Items that arrive within BATCH of each other go out as
  one message. Everything else waits for the digest.
Answers work here and with `colony approve|deny|answer`. The first answer wins, and every Telegram message that
shows the item is edited to say how, where and when it was decided, and loses its buttons. Each report has
👍/👎 buttons too: the owner's rating (the latest tap counts) shows on the report and in every agent's next wake.
When the verifier has checked a report's figures, the report says so: "✓ checked", or a ⚠️ line with what is wrong.
A verdict that arrives after the digest went out edits it, like an answer does.

Setup: a bot from @BotFather, then TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID in .env (`colony doctor` finds the ID).
"""

import html
import json
import urllib.error
import urllib.request
from datetime import datetime, time, timedelta

import colony
from colony import IST, db, fmt, iso, usd

API = "https://api.telegram.org"
ITEMS = "\x00"  # in a stored header: where the reports and questions go
BATCH = timedelta(minutes=2)  # an interruption waits this long for other items to join it
EDIT_DAYS = 3  # messages older than this are no longer edited
HOLD = timedelta(hours=1)  # the longest a due digest waits for running wakes
held_since = None  # when a due digest started waiting
offset = 0  # the next Telegram update to fetch


def creds():
    """(token, chat ID) from .env, or None until Telegram is set up."""
    token, chat = colony.env_value("TELEGRAM_BOT_TOKEN"), colony.env_value("TELEGRAM_CHAT_ID")
    return (token, chat) if token and chat else None


def call(method: str, **payload):
    """One Bot API call. Errors never carry the URL, which holds the token."""
    request = urllib.request.Request(f"{API}/bot{colony.env_value('TELEGRAM_BOT_TOKEN')}/{method}",
                                     data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=payload.get("timeout", 0) + 20) as response:
            body = json.load(response)
    except urllib.error.HTTPError as e:  # Telegram explains what went wrong in the body
        try:
            body = json.loads(e.read())
        except ValueError:
            body = {"description": f"HTTP {e.code}"}
    except OSError as e:
        raise RuntimeError(f"Telegram {method} failed: {type(e).__name__}") from None
    if not body.get("ok"):
        raise RuntimeError(f"Telegram {method}: {body.get('description', 'failed')}")
    return body["result"]


# ---------------------------------------------------------------- what a message shows

PLACES = {"cli": "in the terminal", "Telegram": "on Telegram", "dashboard": "on the dashboard"}


def fetch(kind: str, item_id: int):
    table = {"a": "approvals", "q": "questions", "r": "reports"}[kind]
    return db().execute(f"SELECT * FROM {table} WHERE id = ?", (item_id,)).fetchone()


def decided_how(row) -> str:
    at = datetime.fromisoformat(row["answered_at"]).astimezone(IST)
    return f"{PLACES.get(row['answered_via'], row['answered_via'])}, {at:%a %H:%M}"


def e(text) -> str:
    """Text for a Telegram HTML message: agents' words are escaped, so they can't add formatting or links."""
    return html.escape(str(text), quote=False)


RATING = {1: " 👍", -1: " 👎"}


def show(kind: str, row, now: datetime, n: int = 0) -> tuple:
    """(text, rows of buttons) for one item as it stands now: answered items say how, and lose their buttons.
    A report is item n of its message, rated with buttons that keep showing so a tap can be changed."""
    if kind == "r":
        ok, flag = row["verdict"] == "ok", row["verdict"] not in (None, "ok")  # the verifier's check, if done yet
        text = (f"{n}. {'⚠️ ' if row['urgent'] else ''}<b>{e(row['agent'])}</b>: "
                f"{e(row['text']).replace(chr(10), chr(10) + '   ')}{' ✓ checked' if ok else ''}"
                f"{RATING.get(row['rating'], '')}"
                + (f"\n   ⚠️ <i>{e(row['verdict'].capitalize())}:</i> {e(row['verdict_note'])}" if flag else ""))
        return text, [[{"text": f"👍 {n}", "callback_data": f"r:{row['id']}:1"},
                       {"text": f"👎 {n}", "callback_data": f"r:{row['id']}:-1"}]]
    if kind == "q":
        text = f"<b>#q{row['id']}</b> {e(row['agent'])} asks: {e(row['question'])}"
        if row["answer"]:
            return f"{text}\n→ {e(row['answer'])} ({decided_how(row)})", []
        return text, [[{"text": f"#q{row['id']} {option}", "callback_data": f"q:{row['id']}:{n}"}
                       for n, option in enumerate(json.loads(row["options"]), 1)]]
    text = f"<b>#a{row['id']}</b> {e(row['question'])}"  # a budget approval
    if row["answer"]:
        return f"{text}\n→ {'Approved' if row['answer'] == 'approve' else 'Declined'} ({decided_how(row)})", []
    if row["period"] not in colony.periods(now):
        return f"{text}\n→ No answer in time, so nothing changed.", []
    more, stop = (f"+{usd(row['amount'])}", "Stop for today") if row["agent"] else (
        f"+{usd(row['amount'])} this month", "Stay paused")
    return text, [[{"text": f"#a{row['id']} {more}", "callback_data": f"a:{row['id']}:y"},
                   {"text": f"#a{row['id']} {stop}", "callback_data": f"a:{row['id']}:n"}]]


def render(header: str, items: list, now: datetime) -> tuple:
    """The message as it stands now: the header's first part, reports, what needs an answer, the header's rest."""
    top, _, rest = (part.strip("\n") for part in header.partition(ITEMS))
    reports, asks, buttons, rates = [], [], [], []
    for kind, item_id in items:
        if row := fetch(kind, item_id):
            text, rows = show(kind, row, now, len(reports) + 1)
            (reports if kind == "r" else asks).append(text)
            if kind == "r":
                rates += rows[0]
            else:
                buttons += rows
    buttons = [rates[i:i + 4] for i in range(0, len(rates), 4)] + buttons  # two reports' buttons a row
    parts = [top] + (["<b>Worth knowing</b>\n" + "\n".join(reports)] if reports else []) + (
        ["<b>Needs you</b>\n" + "\n\n".join(asks)] if asks else []) + ([rest] if rest else [])
    text = "\n\n".join(parts)
    if len(text) > 4000:  # Telegram's limit; cut at a line, so no bold tag is left open
        text = text[:text.rfind("\n", 0, 3900)] + "\n…"
    return text, {"inline_keyboard": buttons}


def send(kind: str, header: str, items: list, now: datetime) -> None:
    text, markup = render(header, items, now)
    message = call("sendMessage", chat_id=creds()[1], text=text, reply_markup=markup, parse_mode="HTML")
    db().execute("INSERT INTO telegram VALUES (?, ?, ?, ?, ?, ?)",
                 (message["message_id"], kind, iso(now), header, json.dumps(items), text + json.dumps(markup)))
    db().executemany("UPDATE reports SET sent_at = ? WHERE id = ?", [(iso(now), i) for k, i in items if k == "r"])


def refresh(now: datetime) -> None:
    """Edit every recent message whose items changed, answered anywhere or expired, so it shows the outcome."""
    for m in db().execute("SELECT * FROM telegram WHERE sent_at >= ?", (iso(now - timedelta(days=EDIT_DAYS)),)).fetchall():
        text, markup = render(m["header"], json.loads(m["items"]), now)
        if text + json.dumps(markup) == m["shown"]:
            continue
        try:
            call("editMessageText", chat_id=creds()[1], message_id=m["message_id"], text=text, reply_markup=markup,
                 parse_mode="HTML")
        except RuntimeError:  # e.g. the owner deleted it; don't retry every tick
            pass
        db().execute("UPDATE telegram SET shown = ? WHERE message_id = ?", (text + json.dumps(markup), m["message_id"]))


# ---------------------------------------------------------------- when to send


def waiting(now: datetime) -> list:
    """Everything the owner hasn't answered or seen: today's approvals (and the month's), questions, unsent reports.
    Not jobs' reports: the owner started the job and saw its result, and on Dec 14 2026 they were 11 of 19 lines."""
    return ([("a", r["id"]) for r in colony.pending(now)]
            + [("q", r["id"]) for r in db().execute("SELECT id FROM questions WHERE answer IS NULL ORDER BY id")]
            + [("r", r["id"]) for r in db().execute("SELECT id FROM reports WHERE sent_at IS NULL AND agent NOT LIKE "
                                                    "'job-%' ORDER BY id")])


def seen(now: datetime) -> set:
    rows = db().execute("SELECT items FROM telegram WHERE sent_at >= ?", (iso(now - timedelta(days=EDIT_DAYS)),))
    return {tuple(item) for r in rows for item in json.loads(r["items"])}


def interrupts(kind: str, row) -> bool:
    return kind == "a" or (kind == "q" and row["blocks"]) or (kind == "r" and row["urgent"])


def quiet(now: datetime) -> bool:
    s, local = colony.settings(), now.astimezone(IST)
    if local.weekday() >= 5 and s["quiet_on_weekends"]:
        return True
    start, end = [time.fromisoformat(hm) for hm in s["quiet_hours"].split("-")]
    return (local.time() >= start or local.time() < end) if start > end else start <= local.time() < end


def interrupt(now: datetime) -> None:
    """Send one message outside the digest if something can't wait, the day's interruptions allow it, and it isn't
    quiet hours. Wait BATCH after the first such item, so items that arrive close together go out together."""
    s, shown, hush = colony.settings(), seen(now), quiet(now)
    unseen = [(k, i, row) for k, i in waiting(now) if (k, i) not in shown and (row := fetch(k, i))]
    urgent = [(k, i, row) for k, i, row in unseen if interrupts(k, row)
              and not (hush and not (k == "a" and s["budget_approvals_in_quiet_hours"]))]
    if not urgent:
        return
    if now - min(datetime.fromisoformat(row["created_at" if k == "r" else "asked_at"]) for k, _, row in urgent) < BATCH:
        return
    used = db().execute("SELECT COUNT(*) FROM telegram WHERE kind = 'interruption' AND substr(sent_at, 1, 10) = ?",
                        (colony.periods(now)[0],)).fetchone()[0]
    if used >= s["max_interruptions_per_day"]:
        return  # the rest waits for the digest
    # Whatever else waits goes along, except reports that aren't urgent: those are for the digest.
    now_urgent = {(k, i) for k, i, _ in urgent}
    items = [(k, i) for k, i, _ in unseen if (k, i) in now_urgent or (not hush and k != "r")]
    send("interruption", f"<b>colony</b> · interruption {used + 1} of {s['max_interruptions_per_day']} today",
         items, now)


def digest_due(now: datetime) -> bool:
    s, local = colony.settings(), now.astimezone(IST)
    if (local.weekday() >= 5 and not s["digest_on_weekends"]) or local.time() < time.fromisoformat(s["digest_time"]):
        return False
    return not db().execute("SELECT 1 FROM telegram WHERE kind = 'digest' AND substr(sent_at, 1, 10) = ?",
                            (colony.periods(now)[0],)).fetchone()


def summary(now: datetime) -> str:
    """The digest's own text, short enough to read on a phone: each agent that did something, in one line (the
    headline of its latest wake that wasn't "Nothing new"); problems, only if any; spend. Reports and questions go
    where ITEMS marks."""
    last = db().execute("SELECT sent_at FROM telegram WHERE kind = 'digest' ORDER BY sent_at DESC LIMIT 1").fetchone()
    since = last["sent_at"] if last else iso(now - timedelta(days=1))
    did, problems = [], []
    for name in colony.agents():
        try:
            cfg = colony.load(name)
        except (ValueError, OSError) as err:
            problems.append(f"⚠️ <b>{e(name)}</b> can't run: {e(err)}")
            continue
        runs = db().execute("SELECT * FROM runs WHERE agent = ? AND started_at >= ? AND status != 'running' "
                            "ORDER BY id", (name, since)).fetchall()
        ok = [r for r in runs if r["status"] == "ok" and (r["headline"] or "").strip().lower() != colony.QUIET.lower()]
        if ok and cfg["in_digest"]:
            did.append(f"<b>{e(name)}</b> · {e(ok[-1]['headline'] or 'woke')}")
        if failed := [r for r in runs if r["status"] == "failed"]:
            problems.append(f"⚠️ <b>{e(name)}</b> failed{f' {len(failed)} times' if len(failed) > 1 else ''}: "
                            f"{e(failed[-1]['error'] or 'unknown')[:120]}")
        if any(r["status"] == "stopped" for r in runs):
            problems.append(f"⚠️ <b>{e(name)}</b> stopped at its daily allowance")
        if colony.failures(name) >= colony.MAX_FAILURES:
            problems.append(f"⚠️ <b>{e(name)}</b> is off after {colony.MAX_FAILURES} failures in a row")
    problems += [f"⚠️ Thread #{t['thread_id']} closed at the hop limit" for t in
                 db().execute("SELECT thread_id FROM closed_threads WHERE closed_at >= ?", (since,))]
    month, spent = colony.periods(now)[1], db().execute("SELECT COALESCE(SUM(cost_usd), 0) FROM runs WHERE "
                                                        "started_at >= ?", (since,)).fetchone()[0]
    return "\n\n".join([f"<b>colony</b> · {now.astimezone(IST):%a %-d %b}", "\n".join(did) or "No wakes since the last digest.",
                         ITEMS] + (["\n".join(problems)] if problems else []) + [
        f"{usd(spent)} spent since the last digest · {usd(colony.spent(month))} of {usd(colony.monthly_cap(month))} "
        "this month"])


def tick(now: datetime, hold: bool = False) -> None:
    """hold: wakes are running. A due digest then waits, at most HOLD, so that a Mac woken after digest time sends
    one digest with the catch-up wakes' findings in it, instead of one that misses them by a minute."""
    global held_since
    if not creds():
        return
    if digest_due(now):
        if hold and (held_since is None or now - held_since < HOLD):
            held_since = held_since or now
        else:
            held_since = None
            send("digest", summary(now), waiting(now), now)
    interrupt(now)
    refresh(now)


# ---------------------------------------------------------------- answers from Telegram


def press(data: str) -> str:
    """Act on a button: 'a:<id>:y|n', 'q:<id>:<option>' or 'r:<id>:1|-1'. Returns what Telegram shows the owner."""
    try:
        kind, item_id, choice = data.split(":")
        if kind == "r":
            row = colony.rate(int(item_id), int(choice), via="Telegram")
            return f"Saved: {'useful' if row['rating'] == 1 else 'not useful'}. {row['agent']} sees it at its next wake."
        if kind == "a":
            won, row = colony.answer(int(item_id), choice == "y", via="Telegram")
            outcome = "Approved" if row["answer"] == "approve" else "Declined"
        else:
            won, row = colony.answer_question(int(item_id), int(choice), via="Telegram")
            outcome = row["answer"]
    except ValueError as e:  # gone, expired or malformed
        return str(e)
    return outcome if won else f"Already answered: {outcome} ({decided_how(row)}). This tap is ignored."


def poll(wait: int) -> None:
    """Wait up to `wait` seconds for button taps and act on them: colonyd's pause between ticks."""
    global offset
    chat = creds()[1]
    for update in call("getUpdates", offset=offset, timeout=wait, allowed_updates=["callback_query"]):
        offset = update["update_id"] + 1
        if not (tap := update.get("callback_query")):
            continue
        if str(tap.get("message", {}).get("chat", {}).get("id")) != str(chat):  # only the owner's chat decides
            reply = "This bot only takes answers from its owner."
        else:
            reply = press(tap.get("data", ""))
        try:
            call("answerCallbackQuery", callback_query_id=tap["id"], text=reply[:200])
        except RuntimeError:  # too old to answer, e.g. after a restart
            pass
    refresh(datetime.now(IST))
