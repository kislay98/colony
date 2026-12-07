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
import subprocess
import sys
import time
import traceback
from datetime import datetime

import colony
from colony import IST, fmt

HERE = os.path.dirname(os.path.realpath(__file__))
TICK = 30  # seconds between checks
LOGS = os.path.expanduser("~/Library/Logs/colony")
LABEL = "local.colony.colonyd"
PLIST = os.path.expanduser(f"~/Library/LaunchAgents/{LABEL}.plist")
children: dict = {}  # agent name -> (Popen of its wake, when it was started)
complaints: dict = {}  # agent name -> the config error last logged, so each is logged once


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
        if not colony.alive(r["pid"]):
            close_dead(r["agent"], r["id"], datetime.fromisoformat(r["started_at"]),
                       "the wake process ended without finishing")

    # 3. Start what is due.
    if os.path.exists(os.path.join(colony.ROOT, "STOP")):
        return
    if why := colony.over_monthly(now):  # the global guard: nobody wakes until the owner approves more
        colony.ask(None, colony.periods(now)[1], colony.MONTHLY_STEP,
                   f"All agents: {why}. Approve ${colony.MONTHLY_STEP:.2f} more for this month?")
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
            log(f"{name}: waking, due {fmt(due)}")
            children[name] = (spawn(name), now)
            busy += 1


def main() -> None:
    os.makedirs(LOGS, exist_ok=True)
    log(f"colonyd started (pid {os.getpid()}) for {colony.ROOT}")
    while True:
        try:
            tick(datetime.now(IST))
        except Exception:  # log and keep scheduling; launchd restarts us only if the process dies
            log("tick failed:\n" + traceback.format_exc())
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


if __name__ == "__main__":
    command = sys.argv[1:]
    if not command:
        main()
    elif command == ["install"]:
        install()
    elif command == ["uninstall"]:
        uninstall()
    else:
        sys.exit("usage: colonyd.py [install | uninstall]")
