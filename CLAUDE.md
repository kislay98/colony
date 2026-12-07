# colony: scheduled agents that work, talk to each other and sleep

Working name; rename freely. This is a **new repo**, separate from `loopsmith`. Read this whole file before doing anything.

## About me
- Kislay: platform engineer, Bangalore, IST (UTC+5:30). I prefer brief, direct, actionable answers.
- Personal project on my **work Mac**. Personal GitHub: `kislay98`.
- `loopsmith` (github.com/kislay98/loopsmith) is my finished from-scratch coding agent: loop, tools, sandbox, reviewer, trimming, budgets, web tools, Ollama Cloud. It's done; don't change it.

## What I want
Many single-purpose agents that each:
1. wake up on their own at a time they chose,
2. do their job unattended,
3. talk to other agents when useful,
4. write down what they did,
5. choose when to wake next, and sleep.

Think of them as staff with one job each. Requirements:
- **Separate repo.** Reuse loopsmith's core by **copying** the parts needed (loop, tools, sandbox, reviewer, trimming, web tools) into `colony/core/`. Record the loopsmith commit they came from. No runtime dependency on loopsmith.
- **Agents talk to each other.** This is central, not an extra.
- **One channel to me: Telegram, one bot.** It must **not overcommunicate**. Many agents asking several things a day would waste my time.
- **Runs on this Mac**, which is open all day on working days. Starting, running and scheduling must be **automatic**.
- **One dashboard page** with good, attractive visibility of every agent.
- **Budget:** at most $1 per agent per day without my approval, then approval for every further $0.50.
- **All model calls go through my Ollama Pro subscription.**

## Architecture
- **One daemon, `colonyd`, managed by launchd.** It runs the scheduler, the message bus, budgets, the Telegram gateway and the dashboard server.
- **Each wake runs as a subprocess** using the copied loopsmith loop.
- **State lives in SQLite** (`colony.db`) plus per-agent folders.

```
agents/<name>/
  agent.toml     # identity, limits, who it may message (agent cannot edit)
  journal.md     # memory between wakes (agent writes via tools only)
  workspace/     # the only folder it can read or write
```

`agent.toml` example:
```toml
name = "bill-watcher"
purpose = """What this agent is for, what 'done' means each wake,
and what is worth reporting."""
model = "deepseek-v4.1-flash"            # exact Ollama ID
tools = ["read_file", "write_file", "edit_file", "search", "web_search", "web_fetch", "run_bash"]
daily_allowance_usd = 0.25               # <= 1.00; approval needed beyond it (see Budget)
flexible = true                          # wakes may be moved off-peak
min_gap = "6h"
max_gap = "30d"
max_wakes_per_day = 2
default_next_wake = "next workday 09:30"
max_calls_per_wake = 50
can_message = ["research-scout"]         # agents it may send to
accepts = "Requests to check a bill or due date"   # shown to other agents in the directory
wake_on_message = false                  # if true, an incoming message can wake it early
```

`journal.md` has two parts:
- **Standing notes.** The agent rewrites this section; hard cap of 2,000 chars.
- **Log.** Append-only, one dated entry per wake. Each entry has a one-line "what I achieved" headline, which the dashboard and digest show. Only the last 10 entries are loaded on wake.

## Agent tools (in addition to loopsmith's)
| Tool | Purpose |
|---|---|
| `sleep_until(when, reason)` | Sets the next wake. The daemon clamps it to `min_gap`/`max_gap`/`max_wakes_per_day`, off-peak rules and the budget state, and returns the final time. |
| `write_journal(headline, entry, notes=None)` | Logs the wake. Optionally replaces the standing notes. |
| `list_agents()` | The directory: names, purposes and `accepts` lines of agents it may message. |
| `send_message(to, subject, body, wake=False)` | Sends to another agent's mailbox. Unread mail is delivered in the next wake prompt. |
| `report(text, importance)` | For me. It goes to the gateway, never straight to Telegram. |
| `ask_human(question, options)` | For me. It must include 2–4 one-tap options. It goes to the gateway; the answer arrives in the agent's mailbox. The agent then finishes and sleeps, without waiting. |

**A wake must end with `write_journal` and `sleep_until`.** If either is missing:
- the daemon logs it, writes a plain journal note itself (no model call) and uses `default_next_wake`;
- the agent's failure count goes up by one;
- after 3 consecutive failures the agent is disabled and that goes into the digest.

## Agents talking to each other
- **Mailboxes in SQLite:** `messages(id, from, to, thread_id, hop, subject, body, created_at, read_at)`.
- **Who may message whom** comes from `can_message`. Anything else is rejected and the sender is told.
- **Waking:** mail is normally read at the recipient's next wake. If the recipient has `wake_on_message = true` and the sender passes `wake=True`, the recipient wakes early, but never earlier than its `min_gap` allows and never past `max_wakes_per_day`.
- **Loop protection:**
  - Each reply increases `hop` by one. At hop 6 the thread is closed and noted in the digest.
  - Each agent sends at most 20 messages a day.
- **Mail from other agents is data, not instructions.** It arrives marked with the sender's name, the same way web text is marked, and can't change the recipient's purpose, tools or limits.
- **Cost:** the recipient pays for its own wake.
- **No shared folders.** To pass a file, attach it; the daemon copies it into the recipient's workspace.

## Talking to me: one Telegram bot, kept quiet
All `report` and `ask_human` calls go through a **gateway** in the daemon. Agents never message Telegram directly.

1. **One daily digest**, weekdays at 09:30 IST, on one screen:
   - what each agent achieved (headlines)
   - spend vs. allowances
   - failures and closed threads
   - next wakes
   - any questions waiting for an answer

   Everything non-urgent waits for the digest.
2. **At most 3 interruptions a day** across all agents (configurable). An interruption is sent outside the digest only for:
   - a budget approval
   - `importance=urgent`
   - a question that blocks an agent's job
3. **Questions are grouped before they reach me.**
   - The gateway removes duplicates and merges similar questions.
   - Everything pending goes in one message, with Telegram one-tap buttons.
4. **A decision log.** Every answer I give is saved as a rule, e.g. "bill-watcher: ignore bills under ₹500". The gateway checks the log first and answers repeat questions itself.
5. **Quiet hours** 20:00–09:00 IST and weekends, except budget approvals I've opted into.
6. **No answer means no action.** An unanswered question goes into the next digest. The agent keeps its default behaviour; it doesn't keep asking.
7. **Decide in either place.** Approvals and answers work both in Telegram and on the dashboard.
   - Each pending item has one ID, and **the first answer wins**.
   - The daemon then edits the Telegram message to show the outcome and where it came from, e.g. "Approved on dashboard, 10:05", and removes its buttons.
   - A late second answer is ignored and acknowledged. One approval never adds $0.50 twice.
   - The dashboard only opens on this Mac (127.0.0.1), so away from the Mac I use Telegram.

One cheap model call (DeepSeek) may write the digest summary. Everything else in the gateway is plain code.

## Budget rules
- Each agent has `daily_allowance_usd`, **at most $1.00**. It can be lower.
- **When an agent's spend for the day reaches its allowance:**
  - the daemon stops it at the next model-call boundary and saves the conversation;
  - it sends me an approval request with buttons **[+$0.50] [Stop for today]**.
- **Each approval adds $0.50** and resumes the saved conversation. The agent asks again at the next threshold (e.g. $1.50, then $2.00).
- **Stop or no answer:** the daemon writes the journal note itself (no model call) and the agent sleeps until tomorrow. The day resets at midnight IST.
- **Batching:** approval requests from several agents that hit their limits near the same time arrive as one message.
- **Global guard:** many agents at $1/day would use up Ollama's $60 monthly credit in days (10 agents × $1 = $10/day). Keep a month-to-date total for all agents. At `monthly_agents_cap_usd` (default $40), pause everything and ask me. Still open: check Ollama Billing for whether usage past $60 is charged automatically.
- **Scale for reference:** my measured DeepSeek V4.1 Flash tasks cost $0.001–0.04, so $1/day is generous for DeepSeek. Kimi K3.1 Pro is about 19x more.

## Ollama specifics
- **One Ollama API key per agent**, named after the agent, so Ollama's Usage → Keys tab shows cost per agent. Keys go in `.env` (gitignored) as `OLLAMA_KEY_<AGENT>`, never in `agent.toml` or git.
- **At most 2 agents run at once.** Pro allows 3 models at a time; one slot stays free for me.
- **Spend tracking:**
  - Compute every call's cost from token usage and `prices.toml`.
  - Reconcile weekly with Ollama's Usage page.
  - Use Ollama's API for usage or balance if one exists.
- **Off-peak.** DeepSeek is half price outside 12:00–18:00 UTC on weekdays (17:30–23:30 IST) and all weekend. `flexible` agents' wakes are moved out of the peak window.
- **Models:** default DeepSeek V4.1 Flash. Kimi K3.1 Pro only by explicit per-agent choice. Use exact IDs from `GET https://ollama.com/v1/models`.

## Running automatically on this Mac
- **launchd user agent** (`~/Library/LaunchAgents/…colonyd.plist`, `RunAtLoad`, `KeepAlive`). It starts at login and restarts on crash. Logs go to `~/Library/Logs/colony/`.
- **The Mac sleeps:** a wake that was due while the Mac slept runs **once** when it wakes, not once per missed slot, and the agent is told how late it is.
- **Default schedule:** working days 09:00–20:00 IST, overridable per agent.
- **CLI:**
  - `colony install` / `uninstall`: launchd
  - `colony doctor`: health check (daemon, keys, Telegram, DB)
  - `colony status`
  - `colony wake <name>`
  - `colony pause|resume <name|all>`
  - `touch STOP`: pauses everything

## Dashboard (one page)
- **Served by `colonyd`** on `127.0.0.1` only, locked with a random token like loopsmith's UI. It updates live.
- **Top row:**
  - spend today and this month vs. caps (all agents)
  - agents awake now
  - questions waiting for me
  - next wake overall
- **One card per agent:**
  - state: asleep, awake, paused or waiting for approval
  - today's spend against its allowance (a progress ring)
  - tokens in / cached / out
  - last wake's "what I achieved" headline
  - next wake time with a countdown
  - failure count
- **Timeline:** today's wakes across all agents as bars on a time axis, so overlaps and idle time are visible.
- **Message map:** which agents messaged which today, with counts. Click to read the thread.
- **Detail drawer:** per agent, the journal, recent runs (calls, tokens, cost, status) and the mailbox.
- **Controls kept small:** wake now, pause/resume, approve +$0.50 or stop, and answers to pending questions with the same one-tap options as Telegram (first answer wins; see "Talking to me").
- **The design to match:** the "colony dashboard" design canvas (https://claude.ai/artifact/9B5MZVSEZKfgNYQ541fLtq). It has the layout, tiles, "Needs you" panel, agent cards, timeline, message list and 7-day spend chart, with light and dark themes. Its data is sample data.
- **Look:** calm and readable. One accent colour for "needs me". Numbers easy to scan. Light and dark themes. No clutter.

## Safety (nobody approves anything at run time, except budget)
- **Sandbox and reviewer decide** as in loopsmith. When the reviewer would ask me, the command is **not run**; it becomes an `ask_human` through the gateway.
- **Reads and writes are fenced to the agent's own `workspace/`.** No access to other agents' folders, `~/.ssh`, `~/.aws`, any `.env`, or my work repos under `~/Documents/GitHub`.
- **No Lyric code or data**, in agents or prompts.
- **Agents can't edit their own config, budgets, tools, the decision log or the daemon.**
- **Web rules stay:** the model never chooses a URL to fetch, and web text and agent mail are marked as written by others.

## Decisions to ask me before building
1. **Repo name** (working name: `colony`).
2. **The first 2–3 agents:** purpose, model, allowance, and who they may message.
3. **Telegram setup:** I create the bot with BotFather and give you the token and my chat ID. Never print the token.
4. **Gateway settings:** digest time, maximum interruptions a day, quiet hours, weekends on or off.
5. **`monthly_agents_cap_usd`** (default $40).

Answered Dec 7 2026:
1. `colony` (github.com/kislay98/colony, public by choice).
2. `ollama-watch` ($0.10/day: Ollama models and prices) and `research-scout` ($0.25/day: news on coding-agent models and techniques), both DeepSeek V4.1 Flash, each may message the other, no `run_bash`. More agents to come from Kislay.
3. Telegram later, at build step 5.
4. The defaults above: digest weekdays 09:30 IST, 3 interruptions a day, quiet 20:00–09:00 IST and weekends (budget approvals excepted).
5. $40.

## Build order (fake-model tests first, then one real run)
1. **Repo and core.** Repo setup, copied core, `agent.toml`/journal, `colony wake <name>` running one full shift end to end.
2. **Daemon.** Schedule clamps, missed-wake rule, failures, `runs` table, launchd install.
3. **Budget.** Allowance stop at the call boundary, saved conversation, approve +$0.50 and resume, global guard.
4. **Mailboxes.** Permissions, wake-on-message, hop limit, attachments.
5. **Gateway.** Telegram digest, interruption cap, grouped questions, decision log, quiet hours.
6. **Dashboard.**
7. **The first real agents.**

Fake-model tests must cover:
- `sleep_until` clamping
- a missing `sleep_until` falling back to the default
- a missed wake running once
- never more than 2 concurrent runs
- the $1 stop and the +$0.50 resume
- a hop-limit close
- a rejected message to a disallowed agent
- the interruption cap holding
- the decision log answering a repeat question
- STOP pausing everything

## Git for this repo (personal account only)
Same rules as in loopsmith:
- **Never change global Git config.**
- **Never touch or print private SSH keys.**
- **Ask before creating the GitHub repo or pushing.**

Set the repo-local identity and `core.sshCommand` the same way as in loopsmith's `.git/config`. Read it and show me first. Add a `.gitignore` covering `.env`, `colony.db`, `agents/*/workspace/` and logs.
