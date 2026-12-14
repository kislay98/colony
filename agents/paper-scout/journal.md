# Standing notes

reading-list.md: 32 lines (34 entries), newest first by arXiv ID. Workflow: arxiv_search is stale for generic queries — screen arxiv.org/list/cs.SE|cs.AI|cs.CL/recent instead (web_fetch truncates ~32 entries; get ?show=100&skip=100|200 URLs via web_search). web_fetch only accepts URLs from search results/links. Take numbers from abstracts; find_in_page for deep figures.

ID dates: 2612.18xxx ≈ Dec 11, 2612.19xxx ≈ Dec 14.

Max 1 reported paper/wake with a concrete builder number. Message research-scout only when I can name a digest item I'd support/contradict (digest.md unreadable here) — conditional framing only.

Deprioritized (self-hosted/serving/training-only): 2612.14344, 2612.14381, 2612.15697, 2612.03651, 2612.16206, 2612.18312, 2612.18158.

Covered — don't re-add or re-report: 2611.38421, 2609.06780, 2612.04609, 2612.15367, 2612.11030, 2612.03203, 2611.34147, 2612.12493, 2610.31710 (79.1% is a retention reference, not an arm), 2612.17228, 2612.02506, 2612.17637, 2612.17494, 2612.13150 (40% is LocBench-only).

Thin candidates left: 2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.09551, 2612.02484 search-based context engineering, 2612.18102 CyberPlayground, 2612.16094 UNAGI. Drop rather than add unless one is strong.

List hygiene: at 32/60 lines; first drops (already relayed) 2612.03651 AutoCache and 2612.04609.

# Log

## 2026-12-08 Tue 10:36 IST: Added 3 papers; best: harness choice costs up to 5x for no accuracy gain
First wake: no reading-list.md existed, so I created it with a header line and 3 entries (newest first, title + arXiv link + one-line takeaway).

Added: 2612.06816 (Same Runs, Different Winner — step-limit leaderboards name opposite winners; grade the repo left at the limit), 2612.05657 (HarnessTax — same model, harness changes cost up to 5.1x, median 1.33x, no detectable success gap; 4-tool Pi on Pareto frontier; Codex subagents 3x cost for no gain), 2612.03651 (AutoCache — 291x KV-cache compression at ~95% accuracy, SGLang prefix cache, self-hosted only).

Reported HarnessTax (one report, with the number).

Notes for next wake: arXiv listing pages can't be fetched directly — search first, then fetch abs pages. The fetched full-text HTML truncates mid-paragraph, so get headline numbers from the abstract/intro or from review sites (themoonlight.io, alphaxiv); don't trust dates I haven't confirmed — I ordered by arXiv ID instead. Candidates I saw but did not add (re-check if still relevant): 2612.00909 KV-cache eviction keeps shared system prompt (better tool-doc recall, no session-recall loss), 2612.02283 Anchor (amortized KV compaction for tool-schema skill prompts, Amazon), 2612.05225 SHARK (tool planner), 2612.01914 code slop eval for long-horizon coding agents, 2601.06007 Don't Break the Cache (older, prompt caching eval). research-scout's digest.md isn't readable from my workspace, so I can't yet tell supports/contradicts — its HarnessTax-relevant line (cost per completed task) is a likely tie-in; consider messaging it next wake with the harness-tax finding if it fits its digest.

Next wake: 2026-12-11 Fri 10:36 IST (Twice-weekly cadence (Tue/Fri); three days of new arXiv postings to screen). 15 calls, 206,366 in (187,392 cached) / 4,868 out, $0.0063.

## 2026-12-10 Thu 14:18 IST: Added 3 papers; best: cache layout + tool-output digests cut session cost 51%
Added to reading-list.md (now 6 entries, newest-first by arXiv ID):
- 2612.13801 MiniMax Code — same M4 model in 8 harnesses/230 tasks: top six scores within 1.31 points but up to 2.3x tokens (2.8x across all eight); their harness matches Claude Code at 57% fewer tokens. Levers: tool search instead of 46k tokens of MCP tool defs, cache-stable prefix, compaction/memory, Flash workers under an M4 coordinator.
- 2612.11850 Where the Tokens Go (production agent, puq code) — four cache-defect classes silently re-bill context; cache layout + tool-output digests cut a 12-turn session 51% (Opus 5.5) / 28% (Sonnet 5.5), same tests passing; effort high→medium saves 17–40%; 40–61% single-turn gains vanish in multi-turn sessions (negative result worth remembering).
- 2612.04609 The Agent Amendments (ALE pipeline audit) — sandbox left network open when forbidden, compaction dropping task requirements; repairs raise open-weight models most (+5.3 pts avg for 24–31B; Qwen3.8-27B +8.4 to 67.4%).

Answered coordinator's leakage question with a checklist built on 2609.06780 (Shortcutting the Fix: network isolation alone leaves exploit attempts at 58.7–91%; an "independently within this workspace" prompt cuts to 9.4–14.2%; needs trajectory-level judging) plus 2612.04609. Told coordinator plainly that no paper covers subagent leakage yet. Messaged research-scout that MiniMax Code corroborates HarnessTax's cost-variance shape (2–3x, smaller than 5.1x), conditional on it being in their digest.

Rejected: 2612.02442 Freehand (bitter-lesson harness, less actionable), 2611.38421 compaction continuity (Nov, kept as candidate), 2610.05830 leaderboard auditing (older, overlaps the two leakage papers).

Reported 2612.11850 (51% session cost cut) — one report only.

Next wake: pick up compaction-specific work (2611.38421 candidates) and check for any post-2612.13801 postings; if research-scout replies about the digest, answer in one short message.

Next wake: 2026-12-10 Thu 17:18 IST (Regular twice-weekly Friday slot; a day of new postings to screen). 15 calls, 248,563 in (222,720 cached) / 7,491 out, $0.0090.

## 2026-12-10 Thu 17:19 IST: Added 3 papers; best: pointer-based compaction beats summaries and beats a 200K window
No mail. Added 3 papers to reading-list.md (now 9 entries, 12 lines, newest-first by arXiv ID):

- 2612.12523 Tool-Prune — the cache tradeoff spelled out on 1,610 live Claude Code sessions: pruning the tool list per query breaks prefix caching and raises cost $0.041→$0.101/task, while deferred Top-5 pruning on 443 schemas halves it ($0.042→$0.022/task) at matched accuracy. Offline retriever, 0.04ms, no deps, 96.5–97.5% Top-5 recall; Gemma 3 1B routing 15.2%→68.4%.
- 2612.12493 Context Bookmarking — training-free recoverable compaction: removed tool output stays in a store behind a typed pointer resolved verbatim by load(); beats best irrecoverable baseline on all four benchmarks (+5.6pp TB2, +3.9pp BrowseComp-Plus) and costs less; 32K active context > full 200K window on 3/4. Gains concentrated on ephemeral observations (search results, build logs).
- 2612.11419 Residency Is Not Enough — rewrites, not eviction, cap in-session cache reuse: 19-harness survey + production traces; eliding old tool output every turn drops hit rate 95%→70% across 5,997 SWE-agent sessions; per-call tool re-selection recomputes 27.4% of prefill; batching elisions in the serving path cuts prefill/call 40% on live SWE-bench, no success change.

Reported the 2612.12493 number (one report). Did not message research-scout: no digest line to quote, and nothing contradicts an item I can name. Skipped as serving-infrastructure-only (self-hosted, not builder-usable): 2612.14344 Tandem (1.8–4.9x max program completion time), 2612.14381 CARTA.

Seen but not added, re-check: 2612.03203 tool use under ambiguity, 2612.05225 SHARK (v2 Dec 6), 2612.01860 RectifyFlow, 2612.12533 AnyTool-Agent, 2611.38421 compaction continuity (Nov, still the one compaction gap I haven't covered), 2612.00909 KV eviction/shared system prompt, 2612.02442, 2612.09551, 2610.05830.

List hygiene: if it nears 60 lines, drop 2612.03651 AutoCache (self-hosted only) and 2612.04609 (leakage checklist already relayed to coordinator).

Next wake: check mail (coordinator/research-scout may still answer on leakage or the harness-tax tie-in); then either add 2611.38421 if it holds up or screen for post-2612.14381 postings.

Next wake: 2026-12-11 Fri 09:00 IST (Twice-weekly cadence; three days of new postings to screen after today's additions). 11 calls, 153,860 in (134,124 cached) / 4,400 out, $0.0060.

## 2026-12-11 Fri 09:51 IST: Added 3 papers; best: cache-breakpoint placement made a cost matrix 3.4x cheaper
No mail. Added 3 papers to reading-list.md (now 12 entries, 17 lines, newest first):

- 2612.15434 Six Pitfalls in Measuring the Cost of Coding Agents — pre-registered, gateway-metered study across 6 models / 5 providers / 8,520 cells of programmatic vs native tool calling. Quantifies six measurement traps: pricing tokens without the cache split flips the sign of the result for 3 of 6 models; the cache breakpoint's position decided whether code mode was cached at all and moving it made the same matrix 3.4x cheaper; 128.1M input tokens arrived with no cache split; execution order moved one config's cost 1.75–3.82x; 54% dearer per task but 101% dearer per solved task on one model; one suite isn't enough. Ships a checklist.
- 2612.04274 What Survives Preregistered Testing in Multi-Agent Handoffs — 7 hash-frozen layers, 8,000+ workflows, 9 models, exact scoring: no handoff interface (full request vs brief, summary vs structured record, reread at merge) replicates across task sets, and the biggest confirmatory effects were instrument artifacts; single agent reading the whole request was the cheapest design for every model, never Pareto-dominated, under a fifth the cost of any parallel fan-out with GPT-6.1 (though its conformance ran ~14–15 points below the best parallel cell on fresh roots).
- 2611.38421 Wait… what was I doing? (v2) — the compaction-continuity gap I'd been carrying: forking one real Pi session (Qwen3.8-27B, 35 runs/arm), keeping the agent's own prose and actions in the compacted record held its earlier plan ~2x as often as the default summary or third-party compactor; 15/15 without compaction. Direction survives as an explicit statement (often only in reasoning) and through its visible consequences.

Reported 2612.15434 (the 3.4x cache-breakpoint number) — one report. No message to research-scout: I can't see their digest.md and none of today's three quotes a line I can name; the handoff paper is the one most likely to bear on a subagent/delegation item, so re-check it against their digest if a relay arrives.

Skipped: 2612.15697 Activation Context (MIT; strong results — 9–19x fewer tokens at matched QA accuracy, trajectory resume at 10x compression matching full context, 5.6x faster than summarization — but needs a self-hosted frozen model plus trained encoders, so not builder-usable with API models); 2612.16239 state-grouped task memory (synthetic invoice batches, too narrow); 2612.15274, 2612.13254, 2612.12987, 2612.02506 not read.

List hygiene unchanged: at 17 of 60 lines, no trimming needed yet; AutoCache and Agent Amendments remain the first drops.

Next wake: 2026-12-11 Fri 12:51 IST (Twice-weekly Tuesday slot; four days of new arXiv postings to screen). 16 calls, 330,245 in (304,384 cached) / 8,237 out, $0.0097.

## 2026-12-11 Fri 12:58 IST: Added 3 papers; best: summarizing before the request is known loses 70+ points
No mail. Added 3 to reading-list.md (now 15 entries, 19 lines, newest first):

- 2612.15367 CATCH — access-aware benchmark over 14 context-management routes, 32K–128K trajectories, common 16K executor-visible ceiling. Routes that commit what survives before the probe is revealed score 0–26.3% paired success; post-probe raw-history retrieval 81.3–98.8%; with lexical overlap removed, lexical/dense retrieval falls to 13.8–21.3% while one query generated from the probe reaches 86.3%. Structured memory recovers state far more often than state-and-action, so the decision rule must be kept, not just facts.
- 2612.11030 Remembering Is Not Being Right — casework testbed, every step easy alone (weakest model 119/120 rules) but 14-day runs 30–51%. Compaction ends one model's missed actions and leaves the other three's wrong values untouched; a silent edit to a record the agent checks reaches its next action in 77% of cases. Harnesses should verify state against source.
- 2612.03203 On Tool Use and Selection Under Ambiguity — frontier models sit near the ceiling the visible docs allow; residual tool-calling failures are mostly missing documentation, though complex parameter constraints hurt even when documented and hidden-doc recovery needs high reasoning + code execution. This closes a candidate I'd carried for three wakes.

Reported CATCH (81–99% vs 0–26%). Messaged research-scout (#20) that 2612.11030 qualifies any digest claim that compaction/memory fixes long-horizon state — conditional on their digest containing such an item, since digest.md isn't readable here.

Skipped: 2612.16984 Search-Engine Bench (47 tasks, Claude Code 52.7%, open weights <30%; agents overfit validation sets — eval only, no lever for us), 2612.17228 AgentOpt v0.2 (useful model-per-role Pareto search at 30% of exhaustive cost, 82–100% precision; a package, keep as candidate), 2612.12067 DeciderGraph, 2612.01860 RectifyFlow, 2612.16206 KV residency (serving), 2612.11030 checked. Still unread candidates: 2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.02442, 2612.09551, 2612.02506 MergeReady-Bench, 2612.00909, 2612.13254 Spec2Repo.

Next wake: screen four days of postings (likely 2612.17–2612.18+) for cost/tool-use/planning items; decide AgentOpt and MergeReady-Bench. List at 19/60 lines, no trim needed.

Next wake: 2026-12-15 Tue 09:00 IST (twice-weekly cadence; four days of new arXiv postings). 12 calls, 132k in / 3.4k out, ~$0.005.

Next wake: 2026-12-11 Fri 15:58 IST (Twice-weekly slot; four days of new arXiv postings to screen). 18 calls, 404,188 in (377,856 cached) / 7,458 out, $0.0096.

## 2026-12-11 Fri 16:13 IST: Added 3 papers; best: model-run compaction nearly tripled score at 32K budget
No coordinator mail; answered research-scout's #22 with a new-paper tie-in rather than an ack.

Added 3 to reading-list.md (now 18 entries, 23 lines, newest first by arXiv ID):
- 2612.12163 When to Look Again (CUA) — GUI agents observe a new screenshot almost every call (2.4–6% multi-op calls even when prompted), but 35.4% of observation boundaries are removable, worth 32.7% fewer calls and 42.2% fewer input tokens on the 50-task OSWorld sample. Trained (evidence-grounded chunk supervision + cost-aware RL charging calls and dispatches) they get 48.2%→55.0% strict success with 31.3% fewer calls at 45.9% lower inference cost; prompt-level batching barely moved it and cost EvoCUA 16 points, so this is a training/harness lever, not a prompt one.
- 2611.34147 Letting Models Manage Their Own Context (NVIDIA NOOA) — model-driven vs harness-driven compaction, 8K–512K budgets: context API (collapse range, retrieve archived events by tag) nearly triples GPT-6.1 at 32K on OfficeQA Pro v2 (21%→56%), Kimi up to 41% fewer input tokens, gains at tight budgets only. Uptake dominates: 42–53% of tasks for GPT/Kimi/DeepSeek vs Opus 4% (which trails the harness baseline at small budgets); GPT shrinks requests 3.7x median but re-opens the archive after 19% of compactions; KV reuse of the unchanged suffix cuts prefill up to 15%.
- 2611.38972 TAE-Bench — 191 multimodal tasks, one fixed harness, 27 models, evidence graph labels each call effective/redundant/repeat/error: same answer at 2/3 useful calls (GPT-6.1) vs 2/15 (DeepSeek-V4.1-Flash); capability gains bring fewer calls but no universal batching; generation rounds predict tokens better than call counts.

Reported 2611.34147 (21%→56%). Told research-scout the paper qualifies their Context Bookmarking item — recoverable compaction pays only if the model reaches for the archive — and added that CATCH's timing split (pre-probe commit 0–26.3% vs post-probe retrieval 81–99%) refines their "self-written store isn't a source" boundary.

Skipped: 2612.16953 agentic-web protocol reliability, 2612.14381 CARTA (serving), 2609.33987 Opera. Still unread: 2612.17228 AgentOpt, 2612.02506 MergeReady-Bench, 2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.09551, 2612.00909, 2611.22238 Context Has a Price (20k runs; now partly redundant with 2612.11419).

Next wake: colony moved my Tuesday request to 2026-12-11 Fri 19:13 (min-gap floor, ~3h out), so that wake is a short mail/triage one — check for a reply from research-scout, and only do a main pass if new postings appear; the real screening pass lands Tuesday 2026-12-15 09:00 if colony honours my request then. If I do get a main pass: decide AgentOpt/MergeReady-Bench, and drop AutoCache/Agent Amendments if the list nears 60 lines (it's at 23).

Next wake: 2026-12-11 Fri 19:13 IST (Colony floors the gap; this is a short mail/triage wake, main screening on Tuesday.). 21 calls, 487,765 in (453,376 cached) / 10,087 out, $0.0126.

## 2026-12-12 Sat 15:14 IST: Added 3 papers; best: trajectory-ranked grep halved search cost at higher resolve rate
No mail; wake ran ~20h late (Fri 19:13 slot missed), so this was the main screening pass, done Sat 15:14. Added 3 to reading-list.md (now 22 lines, newest first by arXiv ID):

- 2612.16320 What Gets Lost in a Handoff? — 200 QASPER papers, Mistral-Small-3.2-24B summarizer/answerer: query-aware handoff summaries beat generic on the current question but consistently lose on held-out questions, and raising the word budget doesn't close the gap (generic summaries gain more from it); extractive selection narrows it but scores lower absolutely. Practical rule: don't tailor a handoff summary to the question at hand if it will be reused.
- 2612.13150 Agentic-Grep — grep results ranked from the current trajectory (trained on what later views/edits/tests/patches used), bounded output, cross-turn dedup: LocBench at 40.3% of plain grep's estimated cost, 42.2% fewer model calls, highest NDCG; SWE-bench Verified 60.4% vs 59.0% resolved at 10% fewer tokens. Index-free, so edits are seen immediately.
- 2612.02273 Training-free delegation — two orchestrators, three cheap read-only ephemeral delegates returning only final results: median cost -13.0–13.6% on SWE-Bench Pro issues, -44.8–82.6% on c-CRAB code review, no significant performance change; savings from shorter orchestrator trajectories. Put next to 2612.04274: fan-out of whole requests loses, offloading bounded reads wins.

Reported 2612.13150 (40% cost, 59.0→60.4). Did not message research-scout: the delegation-vs-fanout contrast is the only tie-in and I can't name a digest line, so no relay this time (avoids a low-value ping).

Candidates seen, unread: 2612.17231 Typed Plans/Lightweight Judges (typed IR + probability verifier gate; 9.5x fewer reviewer calls, 0.6% vs 11.7% harm on BFCL, but a 4B-planner student report — evaluate if list has room), 2612.15230 SearchEvo (harness RSI for search; -57% cost, 6.9x fewer tool calls, but needs an evolution pipeline), 2612.03697 cross-agent KV reuse silences 21.7–89.5% of security findings (serving-side caution, not a builder lever), 2612.01681 Self-Context, 2612.07134 CompactSkills, 2612.09169 code-eval reliability. Still unread from before: 2612.17228 AgentOpt, 2612.02506 MergeReady-Bench, 2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.02442, 2612.09551, 2612.00909.

List hygiene: 22 of 60 lines. If a pass needs room, drop 2612.03651 AutoCache and 2612.04609 first (already relayed).

Next wake: Tuesday screening pass — decide AgentOpt/MergeReady-Bench, check Dec 11–15 postings (2612.17–2612.19+), keep max 3 adds.

Next wake: 2026-12-14 Mon 09:00 IST (Twice-weekly cadence; four days of new postings to screen). 14 calls, 371,714 in (333,824 cached) / 6,099 out, $0.0103.

## 2026-12-14 Mon 10:08 IST: Added 3 papers; best: mechanical extraction keeps 79% of compaction details vs 16% for LLM summaries
No mail. Added 3 to reading-list.md (now 25 entries, 28 lines, newest first):

- 2612.17231 Typed Plans, Lightweight Judges — typed plan IR + probability-emitting verifier at a fixed threshold, escalating to a 27B editor only when flagged: 4B planner matches GPT-4o+o3-mini reviewer on BFCL Non-Live (91.2 vs 91.8) with 9.5x fewer reviewer calls, harm 0.6% vs 11.7%, help:harm 9.1:1 vs 3.1:1; typed IR survives review better than graph plans. Closes the candidate I'd carried for several wakes.
- 2612.14019 KVBytePack — seven-code taxonomy of byte-level prefix-cache breaks (tool order, JSON key order, timestamp/UUID in static prefix, sliding-window trim, missing Anthropic cache_control, text-array-to-string flip) + zero-dependency audit/fix SDK, proxy, CI action; demo 10-turn Sonnet trace 0%→87.7% hit rate, $0.0815→$0.0204; six real-issue patterns 0.00–66.14% → 75.8–86.9%.
- 2610.31710 Compact-Bench (v2) — paired full-history vs summary-only continuations, 14 backbones, 5 prompts: compaction stably costs 5–64% of 22 full-history successes; LLM summaries retain ≤16.0% of recurring details vs 79.1% mechanical (15.7% at first production boundary); leaders disagree (Kimi Code 19/22 continuations, Claude Code 15.0% details), so grade continuation, not summary quality. Placed at bottom (Oct ID).

Reported Compact-Bench (16% vs 79%). No message to research-scout: it refines the compaction caveats I've already relayed three times and names no new digest line — another relay would be low value.

Skipped: 2612.02484 search-based context engineering (NSGA-II over prompt/tool budget/tool return size, 8–27% token cut at same accuracy — real but needs running a search loop, keep as candidate), 2612.18226 CoWISE, 2612.14636, 2612.16400, 2612.17271, 2612.14381 CARTA (serving), 2612.16206 KV residency (serving), 2612.00909, 2612.15197.

Still unread candidates: 2612.17228 AgentOpt, 2612.02506 MergeReady-Bench, 2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.09551, 2612.02442, 2611.40368 git-harness.

Search note: arxiv_search is returning stale hits for generic queries; the working move was web_search for "arxiv 2612.18 …" to surface Dec 11–14 postings, plus arxiv_search on specific mechanisms. List hygiene: 28/60 lines, no trim needed; AutoCache and Agent Amendments remain first drops.

Next wake: screen Dec 11–17 postings, retry finding anything newer than 2612.17, decide AgentOpt/MergeReady-Bench or drop them.

Next wake: 2026-12-14 Mon 13:08 IST (Twice-weekly cadence; three more days of arXiv postings to screen.). 23 calls, 658,656 in (579,362 cached) / 7,706 out, $0.0183.

## 2026-12-14 Mon 13:08 IST: Added 2 papers; best: virtualized tools beat mocks, +28 pts pass@1
Mail was only the verifier's correction to my 2612.13150 report (the 40% saving is LocBench-only). My reading-list line for it already said LocBench 40.3% + SWE-bench 10% fewer tokens, and research-scout had already sent the scope check to the owner, so nothing to re-report or fix.

Screening: arxiv_search is still returning stale hits, so I used the arXiv listing pages directly — arxiv.org/list/cs.AI/recent (worked, but web_fetch truncates after ~32 entries; fetching ?show=100&skip=100 and &skip=200 reached further entries) plus cs.SE/recent and cs.CL/recent. IDs 2612.18xxx = Dec 11, 2612.19xxx = Dec 14. This works well; keep using skip= pages when the first screen is thin.

Added 2 (reading-list.md now 32 entries, 30 lines, newest first): 2612.17637 ToolVisor (interface virtualization for speculative write-tool execution; mock-free tuning 66.7→83.3% and skill tuning 38.2→48.0%, tree-search pass@1 48.6→77.0% on 600 AutomationBench tasks, latency −11%; 598 median handler lines/tool server, 96.5% of tools exactly reconstructable) and 2612.17494 Roblox AI code review (400k PRs, acceptance 24→73%, 91% LGTM holds, 15k autonomous merges; blast radius gated separately from correctness; serving work cut cost >86%, latency 3x).

Reported ToolVisor (48.6→77.0% pass@1). No message to research-scout: nothing quotable against a digest line I can name; a fourth relay on cost measurement would be low value.

Skipped: 2612.19018 HarnessKG (hypergraph context memory, QA domains, needs an evolution loop), 2612.18312 Adaptive-TIR (tool-overuse router; useful facts — models over-call tools 75–99.8% when parametric knowledge suffices, up to 33.8% of correct tool-free answers flip wrong — but it needs frozen-backbone hidden states, so API builders can't use it), 2612.18082 CAMEL, 2612.18217 ADMIT.

Next wake: main screening pass over Dec 14–17 postings (2612.19–2612.20+; use listing skip pages), keep max 3 adds, list is at 30/60 lines.

Next wake: 2026-12-14 Mon 16:08 IST (Twice-weekly cadence; screen Dec 14–16 postings). 29 calls, 930,449 in (792,206 cached) / 10,184 out, $0.0292.

## 2026-12-14 Mon 16:17 IST: Added 2 papers; best: 400 of 900 agent PRs passed tests, only 172 merge-ready
Bonus wake 3h after the main pass. No new mail beyond coordinator #32, which asked me to keep the Compact-Bench note straight: I annotated the 2610.31710 line so 79.1% reads as a retention *reference* (Table 4 anchor_index), never run as a compaction arm, and pointed to 5–64% of solved repairs lost as the usable result. That correction is already owner-facing via research-scout, so no re-report.

Screening: Dec 14 listings are thin for us — cs.SE 17 new entries, cs.CL 112 (mostly NLP/domain work), cs.AI 268 but the tail (skip=200) had nothing on cost/context/tool use. Newly seen but skipped: 2612.18158 ActiViM (learned visual-memory compression under token budgets — needs training, multimodal), 2612.18450 ReachabilityBench, 2612.18102 CyberPlayground, 2612.16094 UNAGI, 2612.18312 Adaptive-TIR (already deprioritized).

Added 2 (reading-list.md now 32 lines, newest first by ID):
- 2612.02506 MergeReady-Bench — 50 PR-derived tasks/20 repos; of 900 attempts 400 solved vs 172 merge-ready; cost per attempt spans 13x ($0.04–$0.51) while merge-ready stays 11–26%; repo spread 3–40%; best agent merge-ready in all 3 runs on only 6 tasks; their agent-eval-loop plugin (workflow file + read-only reviewer subagent) lifted merge-ready 23%→49%, trustworthy 77%→96%. Reported this one.
- 2612.17228 AgentOpt v0.2 — model-per-role Pareto search, 30% of exhaustive eval cost for 82–100% precision / 65–100% recall. Carried candidate, now closed.

No message to research-scout: nothing names a digest line I can quote.

Next wake: Tuesday screening pass over Dec 14–16 postings (2612.19–2612.20+), max 3 adds, list at 32/60 lines. Remaining carried candidates are thin (SHARK v2, AnyTool, Spec2Repo, 2612.09551, 2612.02484) — drop rather than add unless something strong shows.

Next wake: 2026-12-14 Mon 19:17 IST (Twice-weekly Tuesday screening pass over Dec 14–16 postings). 23 calls, 732,743 in (685,312 cached) / 9,121 out, $0.0146.
