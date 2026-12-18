# colony: scheduled agents that work, talk to each other and sleep

Read this whole file before doing anything. Personal notes for one checkout (who the owner is, their accounts and
private rules) go in `CLAUDE.local.md`, which is gitignored; keep personal details out of every tracked file.

"The owner" below is the person running colony on their Mac. Times are the owner's local time.

## What colony is for
Many single-purpose agents that each:
1. wake up on their own at a time they chose,
2. do their job unattended,
3. talk to other agents when useful,
4. write down what they did,
5. choose when to wake next, and sleep.

Think of them as staff with one job each. Requirements:
- **Built on loopsmith's loop.** The loop, tools, sandbox, reviewer, trimming and web tools are **copied** from [loopsmith](https://github.com/kislay98/loopsmith) into `core/`, which records the commit they came from. No runtime dependency on loopsmith.
- **Agents talk to each other.** This is central, not an extra.
- **One channel to the owner: Telegram, one bot.** It must **not overcommunicate**. Many agents asking several things a day would waste the owner's time.
- **Runs on a Mac** that is on all day on working days. Starting, running and scheduling must be **automatic**.
- **One dashboard page** with good, attractive visibility of every agent.
- **Budget:** at most $1 per agent per day without the owner's approval, then approval for every further $0.50.
- **All model calls go through an Ollama Cloud subscription** (Pro).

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
work_hours = "09:00-20:00"               # local time; wakes start only inside these hours
weekends = false                         # true: weekends count as working days
can_message = ["research-scout"]         # agents it may send to
accepts = "Requests to check a bill or due date"   # shown to other agents in the directory
wake_on_message = false                  # if true, an incoming message can wake it early
in_digest = true                         # false: its headlines stay off the Telegram digest
```

Fields left out take the `DEFAULTS` in `colony.py`.

`journal.md` has two parts:
- **Standing notes.** The agent rewrites this section; hard cap of 2,000 chars.
- **Log.** Append-only, one dated entry per wake. Each entry has a one-line "what I achieved" headline, which the dashboard and digest show. Only the last 10 entries are loaded on wake; `my_history` searches the rest.

## Agent tools (in addition to loopsmith's)
| Tool | Purpose |
|---|---|
| `sleep_until(when, reason)` | Sets the next wake. The daemon clamps it to `min_gap`/`max_gap`/`max_wakes_per_day`, off-peak rules and the budget state, and returns the final time. |
| `write_journal(headline, entry, notes=None)` | Logs the wake. The headline (at most 100 characters: what it achieved, not how) is what the owner sees in the digest and on the dashboard. Optionally replaces the standing notes. |
| `list_agents()` | The directory: names, purposes and `accepts` lines of agents it may message. |
| `send_message(to, subject, body, wake=False, reply_to=None, attach=None)` | Sends to another agent's mailbox. `reply_to` answers a message (same thread, one more hop); `attach` sends files from the workspace. |
| `read_mail()` | The agent's unread messages, oldest first, marked as written by other agents. The wake prompt only says how many are waiting and from whom. |
| `report(text, importance)` | For the owner: only what is worth their time, never how the agent worked, in one or two short lines (at most 240 characters; longer is refused and the agent rewrites it). `normal` waits for the digest, `urgent` may interrupt. At most 5 a day per agent. It goes to the gateway, never straight to Telegram. Every wake's prompt lists what all agents reported in the last 7 days (`TOLD_DAYS`, jobs left out) and says not to repeat it: on Dec 10–11 research-scout re-reported two papers paper-scout had reported the day before, after the coordinator passed them on. |
| `colony_board()` | Only for agents whose `agent.toml` lists it (the coordinator, the verifier). Read-only: every other agent's job, headlines, reports and next wake over the last 3 days, and the subjects of the mail between agents. No files. `Nothing new` wakes are left out. When it doesn't fit (`BOARD_SHOWN`), each agent gets an equal share and loses its oldest lines first; the newest mail is never cut (until Dec 11 2026 the mail list, printed last, was the part cut). |
| `board_mail(number)` | Only for agents that list it (the verifier). Read-only: one message from the board's mail list in full, marked as written by agents. It stays unread for its recipient. |
| `report_verdict(number, verdict, note)` | Only for agents that list it (the verifier). Records its check of a report's figures: `ok`, `wrong`, `misplaced` or `not found`, with a one-line note (at most 120 characters) the owner reads beside the report. Checking again replaces it. The board shows each report's number (`#r24`) and verdict. |
| `my_history(text)` | Read-only search of the agent's own past, newest first: every journal entry, its mail (sent, or received and already read) and its reports with the owner's ratings and the verifier's verdicts. Every word must appear; each match comes as a passage of up to 700 characters around it. Nothing new is stored. Added Dec 15 2026 after a post on agent memory (hatchery.build, "The bitter lesson for agent memory") showed search over what happened beating summaries written in advance: until then an agent's memory was 2,000 characters of notes and its last 10 entries (about 2.5 days), and paper-scout's notes kept a lesson `find_in_page` had made stale. Text search, not SQL: writing good queries improves sharply with model strength, and our agents run on DeepSeek. Standing notes stay, as the quick index on top. |
| `ask_human(question, options, blocks=False)` | For the owner. Options are 2–4 one-tap choices, `"Yes \| No"`. `blocks=true` (the job can't go on without it) lets it interrupt. It goes to the gateway; the answer arrives in the agent's mailbox, from `owner`. The agent then finishes and sleeps, without waiting. |

**Your own tools.** `tools/<name>.py` adds a tool: `DESCRIPTION`, `PARAMS` (argument name → what it is; all required strings) and `run(**args) -> str`. An agent or job gets it only if its `tools` list names it. It runs inside colony, **outside the sandbox, with colony's access**, so only the owner writes tools: a tool can call an API with a key from `.env` (`colony.env_value`) and the agent sees only the result. Set `LINKS = True` only when the tool's URLs come from a source the owner chose (they become fetchable, like `web_search` results). Errors go back to the model as tool results. Names are lowercase words and can't reuse a built-in tool's name. First one: `tools/arxiv_search.py` (arXiv's own API, newest papers first), used by paper-scout. `tools/find_in_page.py` searches a whole page for some text and returns each passage around it, for the verifier, paper-scout and research-scout: `web_fetch` shows a model only the first 10,000 characters, and a paper runs to 60,000 or more. It opens only URLs `web_fetch` could.

**A wake must end with `write_journal` and `sleep_until`.** The loop stops dead at `max_calls_per_wake`, so when 3 calls are left (`LAST_CALLS`) colony adds a note to the newest tool result telling the agent to finish now. If either is missing:
- the daemon logs it, writes a plain journal note itself (no model call) and uses `default_next_wake`;
- the agent's failure count goes up by one;
- after 3 consecutive failures the agent is disabled and that goes into the digest.

## Agents talking to each other
- **Mailboxes in SQLite:** `messages(id, sender, recipient, thread_id, hop, subject, body, attachments, wake, created_at, read_at)`. Bodies reach the recipient only as `read_mail` output, never in a user message, so a URL another agent wrote never becomes fetchable.
- **Who may message whom** comes from `can_message`. Anything else is rejected and the sender is told.
- **Waking:** mail is normally read at the recipient's next wake. If the recipient has `wake_on_message = true` and the sender passes `wake=True`, the recipient wakes early, but never earlier than its `min_gap` allows and never past `max_wakes_per_day`.
- **Loop protection:**
  - Each reply increases `hop` by one. A thread holds at most 6 messages; the reply that would be the 7th is refused, and the thread goes into `closed_threads` for the digest (`colony status` lists today's).
  - Each agent sends at most 30 messages a day, of at most 5,000 characters each.
- **A coordinator, not a boss.** `agents/coordinator` reads its mail and `colony_board` on every wake and sends a few requests that link one agent's finding to another's job. It has no web tools and doesn't report to the owner. Its requests are mail like any other: each agent decides whether one fits its purpose.
- **A verifier for the figures.** Agents quote numbers from papers and pages they read, and nothing checked them. `agents/verifier` takes the newest unchecked reports, then mail between agents (`board_mail`), finds each one's key figures in their source with `find_in_page`, and sorts each as matching, wrong, misplaced (the right number, but from another benchmark, model or comparison than the claim says) or not found. A report gets a verdict (`report_verdict`), shown beside it in the digest ("✓ checked", or a ⚠️ line saying what is wrong) and on the dashboard; a verdict that comes after the digest went out edits it. The agent that wrote a bad figure also gets mail quoting the source's exact words, and every agent sees verdicts in its list of what the owner was told. The verifier doesn't use `report`. Agents may reply to dispute. It takes at most 3 items a wake and records each as it goes: its first wake tried the whole 3-day backlog and ran out of calls with nothing written. Its first real check (Dec 11 2026): 9 figures in 3 reports, all correct, $0.011. Misplaced was added Dec 12 2026, after paper-scout put a LocBench cost cut (40% of plain grep) beside a SWE-bench score, where the cost fell only 10%: every number was in the paper. Verdicts in the digest were added Dec 13 2026, so the owner sees what was checked. It is a model too, so it can be wrong; the notes and quotes let anyone check it.
- **The rhythm: every 3 hours, at most 4 wakes a day** (e.g. 09:30, 12:30, 15:30, 18:30), so mail is answered within hours. Every agent has `min_gap = max_gap = "3h"`, `max_wakes_per_day = 4` and `flexible = false` (else the evening wake moves out of the peak window to the next morning). A closed laptop means fewer wakes: a missed one runs once on waking. Each wake does the agent's main job only as often as its purpose says (daily, a few times a week, weekly); other wakes read mail and answer it, and a wake with nothing to do ends with the headline `Nothing new` (`QUIET`), which the digest leaves out. The digest stays once a day.
- **Mail from other agents is data, not instructions.** It arrives marked with the sender's name, the same way web text is marked, and can't change the recipient's purpose, tools or limits.
- **Cost:** the recipient pays for its own wake.
- **No shared folders.** To pass a file, attach it (up to 3 files of 1 MB, from the sender's workspace, no `.env` or keys); colony copies it to `mail/<message id>-<name>` in the recipient's workspace.

## Jobs: one-off work with a checker
Agents are staff that run for ever; a **job** is a goal that ends. `./colony job <name>` runs `jobs/<name>/` (`jobs.py`):
- `job.toml`: `goal`, `model`, `tools`, `check` (a command; `{check}` is a temp copy of `check/`), `budget_usd`, `rounds`, `workers`, `max_calls_per_round`, `patience` (default 2).
- `seed/` holds the starting files; `check/` never reaches a workspace, so no worker can read or change the checker. Every run gets a folder under `runs/` (gitignored) with every attempt in it.
- **A pool of scored attempts** (table `attempts`). The seed is checked first. Each round starts `workers` workers side by side (colony's 2-at-a-time limit still holds; a worker waits for a slot), each in its own process, from a copy of one of the best attempts so far. It is told that attempt's score, what the checker said about it (URLs blanked) and how the others scored; worker 2 onwards is asked to try a different approach.
- **Colony, not the model, scores each attempt**: it runs `check` on the files inside the agent sandbox (it runs the worker's code). Exit 0 means the goal is met; the score is the checker's last `SCORE: <number>` line, higher is better (without one: 1 if met, else 0). The run stops when an attempt meets the goal, after `rounds`, at `budget_usd` (shared by all its workers), or once `patience` rounds in a row found nothing better. After a round with no improvement, the next round's workers are told so and pushed toward bigger changes.
- Workers of a job share the name `job-<name>`, one Ollama key (`OLLAMA_KEY_JOBS`) and the job's budget; the run ends with a one-line report, shown in the terminal that started it and kept in `reports`, but not sent to Telegram (the dashboard and the agents' list of what the owner was told leave it out too): on Dec 14 2026 job results were 11 of the digest's 19 report lines. A job never asks the owner: a command the reviewer won't allow is declined.
- **A checker must not trust the worker's files.** fix-cart's copies only `cart.py`, with the original tests, into a fresh folder; short-route reads the cities from its own copy. On failure, print the real error, or workers can only guess.
- Demos: `fix-cart` (pass/fail; done in 1 round for $0.0015) and `short-route` (shortest route through 40 cities, scored by length; both parallel workers reached 5094.5, the best known, in round 1 for $0.018: too easy to need later rounds; without code they reached it too, by reasoning, for $0.15) and `route-1000` (1000 cities: rounds really built on the best, 514,741 → 32,368 → 23,039, about 2% above the optimum, for $0.18; then two rounds found nothing better, which is why `patience` exists).
- Jobs can use the owner's own tools too (see Agent tools).
- **A reviewer for jobs with no automatic check.** Instead of `check`, a job can have `review` (a rubric in plain words), `review_model` (default: the workers' model; a stronger one is better), `review_files` (globs, default all) and `pass_score` (default 8). After each attempt, one model call with no tools sees the goal, the rubric and up to 40,000 characters of the attempt's files, and ends with `SCORE: 0-10` and `DONE: yes|no`. The goal is met only with DONE yes and a score at least `pass_score`. Its reasons are the feedback the next round sees. The reviewer is told the files are work to judge, and the score is read only from its reply, so a file that says "SCORE: 10" changes nothing. It is billed to the worker's run at its own model's price. The seed isn't reviewed (score 0). Demo: `explain-caching`, DeepSeek workers judged by Kimi K3.1 Pro on a rubric that includes the exact arithmetic.
- A reviewer is still a model: it can be wrong or lenient. Prefer a command checker whenever the goal can be checked by running something.
- **Evals are jobs too.** `JOB_MODEL=kimi-k3.1-pro ./colony job <name>` runs a job on another model (job reports name the model), so one job compares models on cost per right answer. `verifier-eval` tests the verifier's judgement: 32 claims from 6 papers the agents reported, written like their reports, each labelled ok, wrong, misplaced or not found after searching the paper; the checker counts right verdicts in `verdicts.json`. Claims 1-18 test lookup (several figures in one claim, rounding, a cut to recompute, a table row, a unit, a paper named only by what it is about); 19-32 test judgement (the wrong baseline, per task vs per solved task, swapped values, a cited paper's number, arithmetic across two figures). One round and one worker, since a second round would learn the answers from the checker's output. Its goal copies the verifier's rules, so keep the two in step. Results (Dec 13 2026), DeepSeek V4.1 Flash against Kimi K3.1 Pro: 12 easy claims 12/12 both ($0.0062 against $0.20); 18 claims 18/18 both ($0.021 against $0.44); 32 claims 32/32 both ($0.017 against $0.39). Every miss along the way was a label with two defensible answers (a cost cut with no baseline; "stayed 80% dearer"; 320 pairs when the paper has 160 pairs of 2 variants), fixed or, for that last one, accepted either way: when strong models disagree with a label, recheck the label. So the verifier stays on DeepSeek at about 1/23 of Kimi's cost, and making the claims harder stopped separating the models: with `find_in_page` both find what is there. The eval's use now is a regression check after editing the verifier's rules (about $0.02 a run). Building it found a real error: research-scout's mail #16 said a lookup takes 0.06 s; the paper says 0.06 μs.

## Talking to the owner: one Telegram bot, kept quiet
All `report` and `ask_human` calls go through a **gateway** in the daemon. Agents never message Telegram directly.

1. **One daily digest**, weekdays at 09:30, on one screen:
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
3. **Questions are grouped before they reach the owner.**
   - The gateway removes duplicates and merges similar questions.
   - Everything pending goes in one message, with Telegram one-tap buttons.
4. **A decision log.** Every answer the owner gives is saved as a rule, e.g. "ollama-watch: don't report dated model tags". The gateway checks the log first and answers repeat questions itself.
5. **Quiet hours** 20:00–09:00 and weekends, except budget approvals the owner has opted into.
6. **No answer means no action.** An unanswered question goes into the next digest. The agent keeps its default behaviour; it doesn't keep asking.
7. **Decide in either place.** Approvals and answers work both in Telegram and on the dashboard.
   - Each pending item has one ID, and **the first answer wins**.
   - The daemon then edits the Telegram message to show the outcome and where it came from, e.g. "Approved on dashboard, 10:05", and removes its buttons.
   - A late second answer is ignored and acknowledged. One approval never adds $0.50 twice.
   - The dashboard only opens on the Mac itself (127.0.0.1), so away from it the owner uses Telegram.
8. **Rate reports.** Every report has 👍/👎 buttons, in Telegram (numbered to match the list) and on the dashboard; the latest tap counts (`reports.rating`: 1 useful, -1 not). Every wake lists the week's reports with the owner's ratings and tells the agent to report more like the useful ones and nothing like the others. The dashboard shows each agent's ratings this month and its spend per useful report (`ratings()`): the measure of whether an agent is worth its cost. Added Dec 13 2026, when 17 reports in 6 days had no signal of which were worth reading.

The gateway is plain code, with no model call. **Telegram messages are short, for a phone:** the digest is one line per agent that woke (its latest headline), then reports under "Worth knowing", questions under "Needs you", problems only when there are any (failures, budget stops, agents switched off, closed threads), and one spend line. Agent names are bold (HTML); agents' own text is escaped so it can't format or link. It lives in `gateway.py`; colonyd runs it every tick and waits for button taps (Telegram long polling) between ticks, so a tap is handled at once. Only taps from `TELEGRAM_CHAT_ID` count. Settings are in `colony.toml`. Interrupting items wait 2 minutes so that ones arriving together go out as one message. A due digest waits while wakes are running, at most an hour, so a Mac that wakes after digest time sends one digest that includes the catch-up wakes. An agent with `in_digest = false` (the coordinator, whose headlines are about its own requests) gets no line of its own; its failures still show. The decision log is the `questions` table: a repeat of an answered question (same wording, ignoring case, punctuation and option order) gets the old answer at once, and a repeat of a waiting one is merged into it. Merging *similar* questions by meaning is not done.

## Budget rules
- Each agent has `daily_allowance_usd`, **at most $1.00**. It can be lower.
- **When an agent's spend for the day reaches its allowance:**
  - the daemon stops it at the next model-call boundary and saves the conversation;
  - it sends the owner an approval request with buttons **[+$0.50] [Stop for today]**.
- **Each approval adds $0.50** and resumes the saved conversation. The agent asks again at the next threshold (e.g. $1.50, then $2.00).
- **Stop or no answer:** the daemon writes the journal note itself (no model call) and the agent sleeps until tomorrow. The day resets at local midnight.
- **Batching:** approval requests from several agents that hit their limits near the same time arrive as one message.
- **Global guard:** many agents at $1/day would use up Ollama Pro's $60 monthly credit in days (10 agents × $1 = $10/day). Keep a month-to-date total for all agents. At `monthly_agents_cap_usd` (default $40, set in `colony.toml`), pause everything and ask the owner; each approval adds $10 for the rest of the month.
- **How it works:** `metered()` in `colony.py` prices every call as it happens and keeps the run's row current. Before each of the loop's calls it checks both budgets and stops the wake there, so the saved conversation is always whole. Pending questions live in the `approvals` table (one ID each, first answer wins); until the gateway and dashboard exist, answer them with `colony status` and `colony approve|deny <id>`. An approval made outside working hours resumes when they start, the same day only.
- **Scale for reference:** measured DeepSeek V4.1 Flash tasks cost $0.001–0.04, so $1/day is generous for DeepSeek. Kimi K3.1 Pro is about 19x more.

## Ollama specifics
- **One Ollama API key per agent**, named after the agent, so Ollama's Usage → Keys tab shows cost per agent. Keys go in `.env` (gitignored) as `OLLAMA_KEY_<AGENT>`, never in `agent.toml` or git. See `.env.example`.
- **At most 2 agents run at once.** Pro allows 3 models at a time; one slot stays free for the owner.
- **Spend tracking:**
  - Compute every call's cost from token usage and `prices.toml`.
  - Reconcile weekly with Ollama's Usage page.
  - Use Ollama's API for usage or balance if one exists.
- **Off-peak.** DeepSeek is half price outside 12:00–18:00 UTC on weekdays and all weekend. `flexible` agents' wakes are moved out of the peak window.
- **Models:** default DeepSeek V4.1 Flash. Kimi K3.1 Pro only by explicit per-agent choice. Use exact IDs from `GET https://ollama.com/v1/models`. Agents pin a checkpoint tag (`deepseek-v4.1-flash:1017`), so a new upstream checkpoint can't change them unannounced: on Dec 16 2026 a 1214 checkpoint appeared that outside runs found worse with thinking off. Every tag needs its own row in `prices.toml`. Jobs and `DEFAULTS` still use the untagged ID.

## Running automatically on the Mac
- **launchd user agent** (`~/Library/LaunchAgents/…colonyd.plist`, `RunAtLoad`, `KeepAlive`). It starts at login and restarts on crash. Logs go to `~/Library/Logs/colony/`.
- **The Mac sleeps:** a wake that was due while the Mac slept runs **once** when it wakes, not once per missed slot, and the agent is told how late it is. colonyd first checks that ollama.com answers, since the network can take a minute to come back; until then due wakes wait instead of failing. A model call times out after 5 minutes (`CALL_TIMEOUT`) and is retried on a fresh connection: on Dec 16 2026 the Mac slept mid-call, the client's default 10 minutes (whose clock stops while the Mac sleeps) kept two wakes on dead connections for 40 minutes, and with both run slots taken no other agent woke and the digest waited.
- **Default schedule:** working days 09:00–20:00, overridable per agent.
- **CLI:**
  - `colony install` / `uninstall`: launchd
  - `colony doctor`: health check (daemon, keys, Telegram, DB)
  - `colony status`
  - `colony dashboard`: open the page
  - `colony wake <name>`
  - `colony pause|resume <name|all>`: an `agents/<name>/PAUSED` file, or for `all` the `STOP` file
  - `touch STOP`: pauses everything
- **After changing colony's code, restart colonyd** (`./colony install` does it). It keeps the code it started with: each wake and job loads the new code, but colonyd's own checks don't. On Dec 11 2026 it refused a new tool, and skipped a wake, until restarted.
- **State:** every wake is a row in `colony.db`'s `runs` table (status, tokens, cost, next wake, error). An agent's next wake is its latest run's `next_wake`; failures are its failed runs in a row. `colonyd` checks every 30 s and logs to `~/Library/Logs/colony/`.

## Dashboard (one page)
- **Served by `colonyd`** on `127.0.0.1` only (`dashboard_port`, default 8765), locked with a random token like loopsmith's UI. It updates live. `dashboard.py` serves `dashboard.html` and a JSON API; the page polls `/api/state` every 5 s and redraws only what changed. `./colony dashboard` prints and opens the URL; the token is made once and kept in `colony.db`, so a bookmark keeps working. Reads take the token in the URL, actions only in an `X-Token` header (another site's page can't send one), and the Host must be 127.0.0.1 or localhost. Agent-written text is always escaped.
- **Top row:**
  - spend today and this month vs. caps (all agents)
  - agents awake now
  - questions waiting for the owner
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
- **Detail drawer:** per agent, its workspace files (what it made; read-only, nothing outside the workspace, no `.env` or keys), recent runs (calls, tokens, cost, status, headline), the mailbox and the journal. Every action taken on the page is logged in `colonyd.log`.
- **Controls kept small:** wake now, pause/resume, approve +$0.50 or stop, and answers to pending questions with the same one-tap options as Telegram (first answer wins; see "Talking to the owner"), and 👍/👎 on each report.
- **Layout:** a "Needs you" panel, top-row tiles, agent cards, the timeline, a message list, a 7-day spend chart and the last 7 days' reports with their ratings. (`CLAUDE.local.md` may link a design to match.)
- **Look:** calm and readable. One accent colour for "needs the owner". Numbers easy to scan. Light and dark themes. No clutter.

## Safety (nobody approves anything at run time, except budget)
- **Sandbox and reviewer decide** as in loopsmith. When the reviewer would ask a person, the command is **not run**; it becomes a question for the owner (Allow / Don't allow). Once allowed, that exact command runs, outside the sandbox, the next time the agent tries it.
- **Reads and writes are fenced to the agent's own `workspace/`.** No access to other agents' folders, the rest of the home folder, `~/.ssh`, `~/.aws`, or any `.env`. In shell commands the sandbox hides the *contents* of home and colony (`file-read-data`), not that files exist, so tools that look in parent folders, like pytest, still start.
- **Every sandboxed command, and each process it starts, gets 150 CPU-seconds** (`ulimit -t`, `CPU_LIMIT`). The loop's 2-minute timeout stops only the shell; without the limit, solvers a job's worker started kept running for hours at full CPU after the job ended.
- **Agents can't edit their own config, budgets, tools, the decision log or the daemon.**
- **Web rules stay:** the model never chooses a URL to fetch, and web text and agent mail are marked as written by others.
- **Keep private data out of agents and prompts:** anything an agent reads goes to the model provider.

## Decisions to ask the owner before building
1. **Repo name.**
2. **The first 2–3 agents:** purpose, model, allowance, and who they may message.
3. **Telegram setup:** the owner creates the bot with BotFather and puts the token and chat ID in `.env`. Never print the token.
4. **Gateway settings:** digest time, maximum interruptions a day, quiet hours, weekends on or off.
5. **`monthly_agents_cap_usd`** (default $40).

## Build order (fake-model tests first, then one real run)
1. **Repo and core.** Copied core, `agent.toml`/journal, `colony wake <name>` running one full shift end to end. **Done.**
2. **Daemon.** Schedule clamps, missed-wake rule, failures, `runs` table, launchd install. **Done** (`colonyd.py`).
3. **Budget.** Allowance stop at the call boundary, saved conversation, approve +$0.50 and resume, global guard. **Done.**
4. **Mailboxes.** Permissions, wake-on-message, hop limit, attachments. **Done.**
5. **Gateway.** Telegram digest, interruption cap, grouped questions, decision log, quiet hours. **Done** (`gateway.py`).
6. **Dashboard.** **Done** (`dashboard.py`, `dashboard.html`).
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

## Git
- **Never change global Git config.** Use repo-local settings only.
- **Never touch or print private SSH keys.**
- **Ask before creating a GitHub repo or pushing.**
- `.gitignore` covers `.env`, `CLAUDE.local.md`, `colony.db`, `agents/*/workspace/` and logs.
