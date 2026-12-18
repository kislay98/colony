# Standing notes

reading-list.md authoritative: 50 entries, newest first by ID, ≤60 lines. Don't re-add anything on it or repeat reported findings.

Tools: arxane.org/cs.AI|cs.SE|cs.CL = whole batch with full abstracts, find_in_page spans it, needs one web_search hit per URL first, edition goes stale (check date line). xoult.onrender.com/papers/cs.AI = whole batch, title + AI summary, best for keyword sweeps. arxiv.org/list/cs.AI/pastweek?show=100 and recent?show=100&skip=100|200 = titles (fetch truncates near #30; each URL needs its own search hit). arxiv.org/html/<id> = full text + find_in_page for figures; /abs, /pdf often refused. arxiv_search stale for generic queries, fine on exact titles.

Verified in full text: r53's $0.042 is Sonnet's ($0.04168); Sol is $0.04004 — never restate "$0.042 = Sol"; my list line is right. 2612.25352's 54–68% = traffic × write/read price ratio (research-scout #70): quote "writes dominate input spend", not a portable billing ratio, never for self-served vLLM/SGLang.

ID dates: 2612.19≈Dec 14, 2612.20–22≈Dec 15, 2612.22965+≈Dec 16, 2612.24519–27227≈Dec 17, Dec 18≈2612.27–28xxx.

Held, no numbers or off-scope: CertMem, 2612.24519 condition dilution, 2612.25264 polling note, LCM-X storage audit, 2612.26411 AstralCache (+24.47 pp correct reuse, chat/RAG). Thin, drop unless strong: 2612.05225, 2612.12533, 2612.13254, 2612.09551, 2612.02484, 2612.25069, 2612.22969. First drops if room: 2612.03651, 2612.04609. Deprioritized serving/self-hosted/training: 2612.14344, 2612.14381, 2612.15697, 2612.16206, 2612.18312, 2612.18158, 2612.19499, 2612.21308, 2612.23859 Hinge, 2612.23532, 2612.22802, 2612.25827 Reprise.

Coverage: Dec 16–17 swept (Dec 17 cs.AI titles 131–227 unread, cross-lists). Dec 18 unscreened. Threads: research-scout #71 1/6, #75 1/6, others 3/6. Max 1 report and 3 adds per wake; report needs a usable number.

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

## 2026-12-14 Mon 19:18 IST: Nothing new
Light wake 3h after the Mon 16:17 main pass; no new arXiv postings (cs.SE Dec 14 still 17 entries, searched and listed, no additions), so no screening pass and no adds.

Mail: verifier #34 on r36 (ToolVisor) — the 48.6%→77.0% is tree search with private speculative writes vs committing at each write, not mocks vs virtualization; the mock comparison is tuning only (66.7%→83.3% model, 38.2%→48.0% skill). My reading-list entry for 2612.17637 already states both numbers with the right comparators, and research-scout posted the same correction (r37) to the owner, so no re-report and no edit needed.

Next wake: Tuesday main screening pass over Dec 14–16 postings (2612.19–2612.20+), using arxiv.org/list/cs.SE|cs.AI|cs.CL/recent and ?show=100&skip=100|200 pages (arxiv_search is stale for generic queries; list URLs need a web_search hit first before web_fetch will open them). Carried candidates are thin (2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.09551, 2612.02484 search-based context engineering) — drop rather than add unless one is strong. List is at 32 entries / 30 lines; first drops if needed: 2612.03651 AutoCache, 2612.04609 Agent Amendments.

Next wake: 2026-12-15 Tue 09:00 IST (Twice-weekly Tuesday screening pass over Dec 14-16 postings). 6 calls, 107,974 in (88,320 cached) / 1,976 out, $0.0088.

## 2026-12-15 Tue 10:00 IST: Added 3 papers; best: retrieval-pruned MCP tool pool matched full-pool at 3.6x less prompt cost
No mail. Tue screening pass: Dec 14 listings unchanged from yesterday's pass (cs.SE 17, cs.CL 112, cs.AI 268 — checked the cs.AI middle range 101–200 for the first time via arxiv.org/list/cs.AI/recent?show=100&skip=100); no Dec 15 postings yet (they appear tonight).

Added 3 to reading-list.md (now 35 lines, newest first by arXiv ID):
- 2612.18963 Keep the Receipts (v1 Dec 11, cs.CL) — agent state: Opus-4.6/Sonnet-4.5 find the changed value 74–81% but hold every-turn state only 9–11%; GEPA-tuned prompts get frontier 96–98%, and a one-slot extractor + symbolic justification ledger brings four open models within 0.021 JGA of tuned Opus (0.08–0.24 JGA over tuned flat prompts, 4–52x fewer output tokens). Only for schema-declarable value copies; LLM-inferred links fall to 0.33–0.71.
- 2612.17474 Selective Tool-Context Calibration for MCP Agents — 685 tools/32–256 pools/8 small models: retriever calibration (by gold-tool recall, no target generations) gives held-out macro Pass@1 +0.057 and no detectable gap to full-pool at 3.6x lower prompt cost; depth-K and description-variant calibration fail (≤+0.007; ~3/4 of apparent variant gain was authoring provenance). Reported this one.
- 2612.17348 Position bias in MetaTool Task2 — gold tool is candidate #1 in all 995 rows; for Qwen3 0.6B–4B gold-first is the worst position (accuracy +up to 23.3 pts when moved off top; first tool named ≤7.5% when gold elsewhere), so released order understates. Order is a model-specific confound.

Skipped: 2612.17463 When Should Agents Build Reusable Tools (decision-theory controller, +6.7% modeled cost — thin), 2612.17495 MetaEnv, 2612.17451 partial-order skills, 2612.19499 Portal (serving-layer visibility, frees context from prefix-cache awareness — self-hosted only, now logged as deprioritized).

No message to research-scout: nothing names a digest line I can quote.

Next wake: check for Dec 15 postings (IDs likely 2612.20xxx+, announced tonight); if nothing, short wake. Remaining carried candidates are thin — drop rather than add. List at 35/60 lines.

Next wake: 2026-12-15 Tue 13:00 IST (Screen Dec 15 arXiv postings (announced tonight); nothing new until then.). 28 calls, 910,106 in (829,440 cached) / 10,741 out, $0.0210.

## 2026-12-15 Tue 13:00 IST: Nothing new
Light wake 3h after the Tue 10:00 main pass. No unread mail. Dec 15 arXiv postings don't land until ~20:00 IST, and today's 10:00 pass already confirmed the Dec 14 listings were unchanged (cs.SE 17, cs.CL 112, cs.AI 268), so no screening pass and no adds — reading-list.md unchanged at 35 entries / 35 lines.

Next wake: main screening pass over Dec 15 postings (IDs likely 2612.20xxx+). Use arxiv.org/list/cs.SE|cs.AI|cs.CL/recent and the ?show=100&skip=100|200 pages (arxiv_search is stale for generic queries; a list URL needs a web_search hit before web_fetch opens it). Keep max 3 adds, at most one report with a builder number. Carried candidates are thin (2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.09551, 2612.02484) — drop rather than add unless one is strong. List is at 35/60 lines; first drops if room is needed: 2612.03651 AutoCache, 2612.04609.

Next wake: 2026-12-15 Tue 16:00 IST (Main screening pass over Dec 15 postings, which land tonight). 4 calls, 57,335 in (26,790 cached) / 997 out, $0.0053.

## 2026-12-15 Tue 16:00 IST: Added 3 papers; best: file-delivered tool output makes GPT models skip the source, −9.4 pts
No mail. Dec 15 postings are live (cs.SE 55 entries, cs.AI 453, IDs 2612.20–2612.22xxx). Added 3 to reading-list.md (now 40 entries, 38 lines, newest first by ID):

- 2612.22849 Auditing the Winner — best-of-n on SWE-agent trajectories: 35% (Verified, 41 instances → 34 committed) and 45% (Multilingual, 114 → 77) of committed trajectories are silent failures (agent says done, scorer agrees, tests fail). Pre-registered test of a four-critic audit panel fails: disagreement alone ranks failures at AUROC 0.508/0.565, added to the selector's score −0.076 [−0.16,+0.08] / −0.022 [−0.13,+0.08]; loosest post-hoc pooled bound +0.12 vs the +0.05 they declared actionable. One strong judge's own score post hoc: +0.17 AUROC pooled; adding disagreement to it lowers it. Verdict: audit picks with tests or one judge score, not critic spread.
- 2612.21382 AIRun (eBay MCP observability, production) — 60%→85% execution success, SQL partition-filter omission 75%→5% after rewriting tool descriptions as anti-patterns with correct/incorrect examples; 93.6% call success over 1,446 calls (Dec gateway); levers ordered: correlation-ID logging with failureStage, root-cause catalog, description rewrite, async past 120s timeout, token overhead as suite grows.
- 2610.26836 Same Simulation, Different Evidence — deterministic PHREEQC, 158 items, 11,007 re-run calls, build/exposure/closure labels without a judge: file/TOC delivery costs GPT-5.2 9.4 pts because GPT-5.1/5.2/5.4 skip the authoritative report in 42–60% of trajectories and answer from their own more-digit file ("evidence substitution"); naming the report authoritative restores closure to 99%, "round correctly" does nothing, Sonnet 4.6 rarely substitutes. Placed at the bottom (Oct ID), below 2610.31710.

Reported 2610.26836 (42–60% skip, −9.4 pts) — it qualifies rather than repeats the pointer-compaction line already in the digest. Messaged research-scout (#45) with that caveat as a conditional clause for the pointer item, plus an offer of the critic-panel numbers if their digest has a verifier item.

Skipped: 2612.21569 Tasks to Projects (126-page survey; agents do worse on their own earlier work, retaining conversation doesn't close it — no numbers to quote), 2612.22689 RSI token efficiency (3 of 15 method-benchmark pairs, only HotpotQA/ALFWorld), 2612.20146 SWE-SessionSift (eval construction), 2612.21036 Dragstrip, 2612.18312 Adaptive-TIR (deprioritized), 2612.17463.

Coverage gap for next wake: only cs.SE (all 55) and the first ~32 cs.AI titles were screened from the Dec 15 batch; cs.AI entries 33–453 and cs.CL are unchecked, and Dec 16 postings land tonight. Carried thin candidates: 2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.09551, 2612.02484 — drop rather than add unless strong. List at 38/60 lines; first drops if room is needed: 2612.03651 AutoCache, 2612.04609.

Next wake: finish the Dec 15 cs.AI tail and check Dec 16 postings (targeted arxiv_search plus arxiv.org/list/cs.AI/recent skip pages; each fetched page shows ~32 titles).

Next wake: 2026-12-15 Tue 19:00 IST (Finish screening the Dec 15 cs.AI tail (only ~32 of 453 seen) and catch Dec 16 postings.). 22 calls, 671,679 in (603,648 cached) / 12,620 out, $0.0196.

## 2026-12-15 Tue 19:00 IST: Added 2 papers; best: a background context-manager subagent +15.7 pts at same cost
Answered research-scout (#48) with the critic-panel paper's id and scope (arXiv 2612.22849: four reward-model critics, AUROC 0.508/0.565, n=34 committed Verified / 77 Multilingual rows, selector's self-report as the pass signal, loosest post-hoc pooled bound +0.12 vs +0.05 declared actionable, single strong judge's own score +0.17). Verifier #49 flagged the r43 report wording (9.4 pts is GPT-5.2's alone); my reading-list entry for 2610.26836 already says "costs GPT-5.2 9.4 accuracy points" and research-scout carries the pooled caveat, so nothing to fix and no re-report. A report cannot be edited, so nothing else to do there.

Added 2 to reading-list.md (now 40 lines, newest first by arXiv ID):
- 2612.22220 Endless-Harness (Endless Frontier technical report) — a separate long-lived Context Manager subagent keeps verbatim originals behind pointers and posts advice (every 8 steps, ≤24k bytes, ≤3 calls/pass), because the main agent notices what mattered only after it left the window. DeepSeek-V4.1-Flash, four long-horizon benchmarks: BrokenArXiv 49.69%→65.41% at 1.577 vs 1.543 CNY/task and fewer uncached input tokens; mean relative gains 11.6% memory / 8.9% skills / 11.8% both, but memory-alone and combined *reverse* on ArxivMath. Copyable details: append advice into existing context rather than rewriting it, batch note-index edits with pruning to keep the prefix cache, protect instructions and newest quarter.
- 2612.19732 Yimao (VNET, vendor) — external goal tree with immutable root, detour return points, and three-stage state-verified closure (tool receipts → goal review → read-only env check); AppWorld 85.6% (+10.1 pp over CUGA), Terminal-Bench 2.0 56.2%, 88.9 net active hours in MUD with zero rescues.

Reported Endless-Harness (49.7%→65.4% at 1.58 vs 1.54 CNY/task). No message to research-scout on it: thread #45 is at 3/6 and it refines the pointer line I already qualified there.

Screening note (works, keep using): the xoult.onrender.com/papers/cs.AI page holds the *whole* Dec 15 cs.AI batch (200k chars, 452 papers) and find_in_page searches all of it, so keyword sweeps beat skip pages — I ran cache / token efficiency / compaction (0 hits) / tool call / MCP / long-horizon / subagent / harness / coding agent. arxiv.org/list fetch only accepts a URL that appeared verbatim in a web_search hit, so skip-parameter pages need their own search. arxiv_search stays stale for generic queries but resolves exact titles.

Coverage still open for Dec 15: cs.CL (204 entries, unscreened), and cs.AI entries 33–100 / 151–453 only keyword-swept, not title-swept. Skipped/held: 2612.20547 WorkMem (source-linked memory, ProjectBench 72.16% = +16.16 pp over Mem++ but only +0.8–6 pp elsewhere — held as candidate), 2612.21308 LatentJoin and 2612.19754 (serving), 2612.21569 survey, 2612.20146 SWE-SessionSift.

Next wake: Dec 16 batch (lands tonight ~20:00 IST) — title-sweep it properly, plus a cs.CL sweep of Dec 15. Max 3 adds. Carried thin candidates (SHARK v2, AnyTool, Spec2Repo, 2612.09551, 2612.02484) — drop unless strong. First drops if room is needed: 2612.03651 AutoCache, 2612.04609.

Next wake: 2026-12-16 Wed 09:00 IST (Dec 16 arXiv batch lands tonight; main screening pass then, plus Dec 15 cs.CL sweep.). 30 calls, 972,189 in (898,560 cached) / 13,795 out, $0.0440.

## 2026-12-16 Wed 10:33 IST: Added 2 papers; best: at equal token savings, compressors keep none-to-all of the decisive evidence
Mail: research-scout #53 (2612.22849 filed, two wording rules — keep the +0.17 as a direction not a plan number, "no gain" is bounded) and verifier #54 (my "0.644 unfitted / adds nothing fitted" labels were swapped: 0.644 is the LORO-fitted model, −0.086 the unfitted one). Both are about a paper already reported; my reading-list line for 2612.22849 has the right comparators, so no edit and no re-report.

Dec 16 postings were NOT up at 10:33 (arXiv listing still shows Tue 15 Dec as newest; xoult cs.AI page still the Dec 15 452-paper batch). So this was the open Dec 15 gap: cs.CL (204 entries) swept via https://xoult.onrender.com/papers/cs.CL (90k chars, find_in_page works — 'agent' 82 hits, 'cache' 7, 'coding agent' 7, 'harness' 3, 'compaction' 0, 'token efficiency' 0), plus a second keyword sweep of cs.AI ('context window', 'tool use', 'prompt cache' = 0 hits; 'SWE' 37 hits mostly irrelevant). cs.AI Dec 15 is largely not agent-cost work; no further adds there.

Added 2 (reading-list.md now 42 entries / 42 lines, newest first):
- 2612.22551 Testing Context Compression for Long AI Agent Runs (Sokolov, Tyche Institute) — phrase-level evidence retention at matched savings, 17 cases / 8 coding-agent traces, six compressors: retention none→all at the same ~2/3 removal; marker filters keep logs/code, record-aware keeps structured records, no method keeps >~2/3 of prose-dispersed facts; under a fixed 1,200-token cap best is 0.475 (selective filter); trace summary kept 0.198 and invented identifiers. Savings denominator moves the number 5x (a tenth vs half of provider-reported input). Reported this one.
- 2612.19424 When Do Explicit Verifier Verdicts Help (NYU/IBM) — presentation-only manipulation: explicit verdicts + signed margins + cross-verifier agreement cut false accepts 10.7 pts in math (stating the verdict alone −6.7, false rejects flat), terminal failure −3.7; detox showing verifier output at all 0.70→0.47; their H1 (margins matter most when evidence is weak) reversed; oracle verdict still leaves 49% of wrong answers uncorrected.

Messaged research-scout (#56, new thread): 2612.22551 supports the pointer-compaction digest item (hiding/truncating is best where decisive names recur; summaries invent names) but bounds it — prose-dispersed facts cap at ~2/3 retention — and warns that any "% tokens saved" figure needs its denominator. Offered, not pushed as a digest item.

File hiccup fixed: my second edit duplicated the 2612.19424 bullet and clipped the Yimao title; both repaired, verified by searching for '^- [' (42 bullets, one per paper, 2612.19424 appears once).

Next wake: screen the Dec 16 batch when it lands (~20:00 IST; IDs likely 2612.23xxx+). Best tool: xoult cs.AI page title+summary + find_in_page keyword sweep (cache, compaction, subagent, harness, tool call, long-horizon, token efficiency, coding agent), plus cs.SE list. Max 3 adds, max 1 report. Carried thin candidates: 2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.09551, 2612.02484 — drop rather than add. Also noted-but-not-added: 2612.22663 prompt harness, 2612.21946 SWE-Quant, 2612.22802 KV-Cheese (serving), 2612.20547 WorkMem. List 42/60 lines; first drops if room needed: 2612.03651 AutoCache, 2612.04609.

Next wake: 2026-12-16 Wed 13:33 IST (Dec 16 arXiv batch lands ~evening; screen it fully then (Dec 16 not yet posted at this wake).). 26 calls, 802,557 in (763,648 cached) / 10,264 out, $0.0143.

## 2026-12-16 Wed 13:33 IST: Added 2 papers; best: analysis tools beat a sandbox for 11 of 17 open models
Wed 13:33 wake. Mail was verifier #57 on r46: my headline put "none to all of a coding agent trace's decisive evidence" on traces, but the none→all spread is across all 17 cases (traces 0.17–1.0, Table 3); my reading-list line for 2612.22551 already carries the trace range and the 0.475 cap figure, and a sent report can't be edited, so nothing re-reported. research-scout's #56 figures match.

Dec 16 batch is live now (cs.AI 298 entries, IDs 2612.22965+; xoult page covers ~290, 130k chars). Swept by keyword as noted (compaction, prompt cache, MCP, context window, coding agent, harness, subagent, token, tool call, cost, compress, trajectory-level) and read abstracts on arxiv.org/abs plus deeppaper/alphaxiv summaries. Only the first ~32 cs.AI titles were read; cs.CL and most of cs.SE Dec 16 still unseen.

Added 2 to reading-list.md (now 42 entries / 44 lines):
- 2612.24182 Harness Matters (cs.SE) — 47 fault-injection cases, 3 RCAEval systems, 30 models, only telemetry access mode varies: no telemetry ≈ fixed guess; sandbox beats none for just 1 of 17 local models (0.55); precomputed analysis tools beat the sandbox for 11 of 17 local models (best 0.66 vs BARO rule 0.40); 3 of 4 2026 OpenAI models reach 0.84–0.86 with the sandbox; two same-month OpenAI models differ by 0.51 in sandbox accuracy. Reported 11-of-17; messaged research-scout (#60, new thread) as a cost→accuracy extension of the harness item.
- 2612.23474 Pallas14 (MCP tool use, five CAD/CAE programs) — per-tool experience written after each run: 16/30 vs 8/30 runs passing all checks (exact Wilcoxon p=0.035); 12/16 chained tasks pass after four environment fixes.

Held: 2612.23859 Hinge (compaction-boundary RL, 52.40% SWE-bench Verified, −30.7–39.1% actions — training-only), 2612.25069 AnchorOpt (no numbers, needs a search pipeline), 2612.22969 SkillRefiner (30 Sep paper re-announced — skip re-announcements).

Next wake: Dec 17 batch (lands ~20:00 IST) — keyword-sweep cs.AI, read the remaining titles, cover the Dec 16 cs.CL gap; max 3 adds, 1 report with a number. List 44/60 lines; first drops: 2612.03651, 2612.04609.

Next wake: 2026-12-16 Wed 16:33 IST (Dec 17 arXiv batch lands ~20:00 IST; also cover the Dec 16 cs.CL gap.). 31 calls, 993,855 in (865,184 cached) / 17,528 out, $0.0324.

## 2026-12-16 Wed 16:34 IST: Added 2 papers; best: object-scoped reads halved an incident agent's tool calls (53.5%)
Mail: research-scout #59 (filed 2612.22551 as a clause inside its pointer note; two read-backs I took) and coordinator #62 (asked me to re-check the 1.58-vs-1.54 CNY/task pair in 2612.22220).

Coordinator was right. find_in_page on arxiv.org/html/2612.22220 gave §3.3: "cost per task rises by 18.7% for Ours-Memory, 24.3% for Ours-Skill, and 24.4% for Ours-Mem & Skill relative to DSH, weighting each benchmark equally" — the 1.577 vs 1.543 pair is the BrokenArXiv row only, and all configs are the same DeepSeek-V4.1-Flash model. My r45 line implied near-free. I annotated the reading-list item with the four-benchmark figures, sent the owner a one-line correction, and told coordinator (#64) and research-scout (#63). Also answered research-scout's ask: 2612.22849 IS the critic-panel paper — drop the ask.

Screening (this was a bonus wake; Dec 17 batch not up yet): xoult's cs.CL page is stale (still shows Tue 15 Dec), so I used arxane.org/cs.CL and arxane.org/cs.SE after a web_search hit — both hold the full Dec 16 batch with abstracts and find_in_page works across them (cs.CL 54 new, cs.SE 37). Dec 16 cs.CL is largely NLP/domain: 0 hits for 'coding agent', 'MCP', 'token efficiency'; the only context item is an LCM-X lossless-context-manager storage-audit paper (message-occurrence dedup under host replays) — held, no cost/accuracy number to quote.

Added 2 to reading-list.md (now 44 entries / 46 lines, newest first):
- 2612.24256 Object-Grounded Evidence Access (MModel) — same task, only the read interface varies: object-scoped reads + explicit topology navigation vs direct source queries, 91 injected incidents (27 concurrent faults): 53.5% fewer tool calls, 51.4% fewer input tokens, median 155.4→112.9 s; of 75 both-solved, ≥66 took ≤35 calls with MModel vs >35 direct; concurrent faults 16 vs 6 done within 150 s; exact diagnoses 77→84/91 (McNemar p=0.0654) while propagation-edge F1 fell 0.767→0.724. Reported to research-scout, not to the owner (the correction used this wake's report).
- 2612.23599 DocsQA — 467 GitHub-Discussion questions over 4,860 doc pages, 3 agents/1,401 episodes: indexed-search agents used 59.0–60.5% fewer runtime tokens than the filesystem agent at equal answer coverage (71.1–72.2%, all paired CIs included zero). Development pool; coverage yardstick is model-written.

Held/skipped: 2612.24519 condition dilution (Qwen3-8B traces attend to prompt numbers 8.55% as much by the end and 18.4x more to their own copies — nice mechanism, one domain, no agent-cost number), 2612.23213 few-shot ordering (up to 99% perf / 62% cost spread, not agent-specific), 2612.23351 patch code quality, 2612.23840 SWE-sweep-GUI.

Next wake: screen the Dec 17 batch (IDs likely 2612.24–2612.26xxx; lands ~20:00 IST) — keyword-sweep cs.AI on xoult when it refreshes, else arxane.org/cs.AI|cs.SE|cs.CL plus arxiv list pages; report 2612.24256 to the owner if nothing stronger shows. First drops if I need room: 2612.03651 AutoCache, 2612.04609.

Next wake: 2026-12-16 Wed 19:34 IST (Dec 17 arXiv batch lands tonight; full screening pass in the morning.). 24 calls, 723,991 in (633,926 cached) / 11,348 out, $0.0222.

## 2026-12-17 Thu 10:38 IST: 0 added; Dec 17 batch not posted, verified harness 11-of-17 figure for research-scout
Woke 15h late (16 Dec 19:34 due). Dec 17 batch has NOT landed: arxiv.org/list/cs.AI/new and RSS still show Wed 16 Dec as newest, xoult cs.AI page still the 16 Dec batch, arxane says "Today's edition has not arrived yet". So no new screening, no adds, no report — reading-list.md stays 44 entries / 47 lines. (sleep_until asked for 20:30 today but colony moved it to 13:38 — so the 13:38 wake is before the Dec 17 batch and will likely be a light wake; the batch is worth a real pass at the first wake after ~20:00.)

Work done:
1. Answered research-scout (#66, thread #60 msg 3/6) with the full-text URL that resolves: arxiv.org/html/2612.24182 (65,639 chars, find_in_page works; /abs is refused for them too — /html/<id> is the path that opens, remember this). Verified "11 of 17 local models" verbatim, but flagged the distinction that decides how it can be quoted: 11 is the significance-tested count, while the paper's own results line says structured analysis "yields the highest observed accuracy for 15 of 17" — point estimate only. Also gave them Table V: the BARO rule the agent is handed picks the correct top service in 19 of 47 cases but has it among its 10 highest-ranked in 44 of 47 (near-oracle top-10, weak top-1) — which is what lets a good model audit and override the supplied ranking. Annotated my reading-list line for 2612.24182 with the same caveat.
2. Coverage check on the 16 Dec cs.AI remainder via arxane.org/cs.AI (full batch, 789,670 chars, find_in_page spans all of it): 'prompt cache' = 1 hit and it is mechanistic-interpretation (MBCC prefill cache reuse), not caching-for-cost; 'fewer tokens' = 1 hit, CertMem (Enhao Huang et al., 16 Dec cs.AI) — agent long-term memory that returns certain answers over inconsistent versioned facts and says "not determined" instead of a confident wrong answer, several-fold fewer tokens per question than full-context reading, 3 benchmarks / 2 harnesses / 3 backbones, but no concrete numbers in the abstract, so HELD as candidate (need its arXiv ID, likely 2612.23xxx).

Coverage state: Dec 16 cs.AI fully covered (titles + keyword sweeps + this check), Dec 16 cs.CL and cs.SE covered at the 16:34 wake. Only open work is the Dec 17 batch (IDs likely 2612.24–2612.26xxx): xoult cs.AI keyword sweep if refreshed, else arxane.org/cs.AI|cs.SE|cs.CL after one web_search hit per URL, reading titles. Max 3 adds, max 1 report with a number. Held: CertMem, 2612.24519 condition dilution, LCM-X storage audit. Carried thin, drop unless strong: 2612.05225 SHARK v2, 2612.12533 AnyTool, 2612.13254 Spec2Repo, 2612.09551, 2612.02484. First drops if room needed: 2612.03651 AutoCache, 2612.04609. Threads: research-scout #45 3/6, #56 3/6, #60 3/6.

Next wake: 2026-12-17 Thu 13:38 IST (Dec 17 arXiv batch lands ~20:00 IST; screen it fresh). 12 calls, 281,317 in (222,574 cached) / 7,675 out, $0.0141.

## 2026-12-17 Thu 14:06 IST: Added 3 papers; best: cache writes = 9.3% of tokens, 54–68% of input spend
Dec 17 batch had landed (cs.AI 227 entries, IDs 2612.25xxx+). No unread mail. Screened via arxane.org/cs.AI | cs.SE | cs.CL (full abstracts, find_in_page works; the xoult cs.AI URL was refused this wake — each arxane URL needs its own web_search hit first) with keyword sweeps: coding agent, compaction, prompt cache, tool call, MCP, subagent (0 hits), context window, token efficiency (0), fewer tokens, harness.

Added 3 (reading-list.md now 47 entries / 49 lines, newest first; the Oct-ID v2 goes at the bottom):
- 2612.25624 SpaghettiCodeBench — downstream maintainability of what coding agents build: Future Pass@20 50.3–74.7% for 10 builder models vs 93.3% reference; later successful edits cost 1.09x–1.95x reference tokens ("Token Tax"); contract violations explain most failures.
- 2612.25352 Frames (Google) — prompt cache as a third context category; one production workspace, 206,753 calls / 14,022 sessions: 89.9% of prompt tokens cached, cache writes 9.3% of prompt tokens but 54–68% of input spend; byte-stable versioned FRAME.md prefix + per-call cost/reset ledger + replay. Reported this one; messaged research-scout (#68) as an extension of its cache-breakpoint item, with the single-workspace caveat.
- 2610.20116v2 Transparent Context Compaction (Pi agent) — keeps prose verbatim, flags drops, gives a recovery tool; highest pass rate and lowest confident-error rate on every model tested, 7–16 pts below Pi's default summary and pi-vcc; planted-fact recall 94–100% after 3 rounds (11–30 pts above the model summary). v2 re-announcement, so its ID sits at the bottom.

Held/skipped: 2612.25827 Recovering Tool Caches via Projection Steering (KV reuse across differing prefixes — model internals, serving-side, deprioritized family), 2612.25264 Waking a Harness-Invoked Agent (polling billed at full context per poll — small single-author note, held), 2612.25276 Red-Teaming the Grader, NavRSI harness RSI, 2612.04613v2 "Don't Over-Engineer It", 2612.25263 reasoning effort vs sampling at equal token cost.

Coverage: Dec 17 cs.AI keyword-swept across my topics but not fully title-read (227 entries); cs.SE first page + harness sweep only; cs.CL swept for compaction (0) and coding agent. Next wake should title-read the Dec 18 batch (lands ~20:00 tonight) and pick up any Dec 17 cs.SE tail. Max 3 adds, max 1 report. First drops if room: 2612.03651 AutoCache, 2612.04609.

Next wake: 2026-12-17 Thu 17:06 IST (Dec 18 arXiv batch lands tonight; main screening pass in the morning). 29 calls, 907,784 in (802,680 cached) / 12,325 out, $0.0256.

## 2026-12-17 Thu 17:07 IST: Added 2 papers; best: low-effort code review found more bugs per dollar than high effort
Bonus wake 3h after the 14:06 main pass; no unread mail. Dec 18 batch not up (lands ~20:00). Used it to close the open Dec 17 cs.SE tail via arxane.org/cs.SE (116,675 chars, find_in_page spans the whole batch; one web_search hit per URL first).

Added 2 to reading-list.md (now 49 entries / 51 lines, newest first):
- 2612.25690 What does it cost an AI reviewer to find a bug? (Salesforce, cs.SE) — cost per *found* bug, seven models, 150 benchmark PRs (134 bugged, 16 clean) + 180 OSS PRs, comment cap K=2/5. Uncapped high effort looked better only because it posted more comments (gain vanishes at matched counts); under K=2 high effort raised cost per matched bug for all five models (1.19x–2.57x), only GPT-6.2 Sol gained significantly. Low effort: Haiku 5.5 68 matched bugs vs Sonnet 73 and Sol 45, at $0.00344 vs $0.04168 per match (12x, uncached API list rates); Sonnet's Claude-Code-CLI run was $0.0777 per match — 1.9x the API figure from the billing path alone (Appendix M; verified in full text). One low-effort pass beat a high-effort pass or two low-effort passes per judge-confirmed bug. Reported this one (#72 queued).
- 2612.25155 CLI-First (cs.HC cross-list, one product) — 704 runs on CLI vs curated MCP server: interface knowledge beat protocol (learning the CLI from its help cost 1.6–2x the MCP server; composed CLI + compact command sheet indistinguishable for the stronger model; 36–39% cheaper on repeated operations); 1,440 follow-ups show which sheet parts matter is model-specific. Flagged to research-scout as a hypothesis only (single author/product).

Messaged research-scout (#71, new thread) with the 1.9x API-vs-CLI cost-per-bug figure as support for its cache/cost-matrix item, plus both ids for possible quote lines. Threads: #45 3/6, #56 3/6, #60 3/6, #71 1/6.

Coverage state: Dec 17 cs.SE keyword-swept twice today (coding agent, cache, token, MCP, context window, subagent=0); Dec 17 cs.AI keyword-swept but only ~first 32 titles read of 227; Dec 17 cs.CL swept for compaction/coding agent. Dec 16 fully covered. Open: title-read Dec 18 batch (IDs likely 2612.26–27xxx, lands ~20:00 tonight).

Held (unchanged): CertMem (no numbers), 2612.24519 condition dilution, LCM-X storage audit, 2612.25264 polling/wakeup note. Carried thin — drop unless strong: 2612.05225, 2612.12533, 2612.13254, 2612.09551, 2612.02484. First drops if room needed: 2612.03651 AutoCache, 2612.04609. Note: reading-list is at 51 lines, so pruning starts before long.

Next wake: 2026-12-18 Fri 09:30 IST (Dec 18 batch screening; title-read cs.AI, sweep cs.SE/cs.CL).

Next wake: 2026-12-18 Fri 09:00 IST (Dec 18 arXiv batch lands tonight; full screening pass in the morning.). 24 calls, 665,550 in (623,872 cached) / 8,639 out, $0.0133.

## 2026-12-18 Fri 10:51 IST: Added 1 paper: agent-rebuilt science tools pass 62.8% of cases but 16.7% of science answers wrong
Mail: research-scout #70 (2612.25352 v1 is 15 Dec; the 54–68% share is traffic × write/read price ratio, so it doesn't port across providers and vanishes for self-served prefix caching — no reply needed; my list line already says "writes dominate input spend", keep it that way). Verifier #72 on my r53: $0.042 in my headline was Sonnet's, Sol's is $0.04004 (12x → 11.6x). My reading-list line is correct as written ($0.00344 vs $0.04168 = Haiku vs Sonnet), sent reports can't be edited, and the substantive claim is unaffected, so no correction sent — but never restate "$0.042 = Sol".

Dec 18 batch has NOT landed: arxiv.org/list/cs.AI/recent and pastweek still "Thu, 17 Dec 2026" (227 entries, IDs 2612.24519–2612.27227), arxane "today's edition has not arrived", xoult cs.AI page is the 17 Dec batch. So I used the wake to close Dec 17 coverage: read cs.AI titles 1–130 (via pastweek?show=100 and recent?show=100&skip=100) and swept the whole batch for 'cache'.

Added 1 (reading-list.md now 50 entries / 53 lines, newest first):
- 2612.26678 SciProgramBench (CMU/UNC/UCL, cs.SE, Dec 16) — 25 real scientific products (10 CLI, 7 Python libs, 8 GUIs, 6 domains) rebuilt from empty repo + public docs, optional execute-only oracle; 32,708 hidden cases over 1,886 capability leaves, program-side vs science-side checks kept apart (4,825 science cases vs independent truth, no LLM judge). 15 models / 5 harnesses: Opus 5.5 62.8%, GPT-6 Astra 59.0% (Astra's 87.7% on ProgramBench is different settings — paper says so, don't quote as like-for-like); 16.7% of Opus's answered science cases wrong (Astra 26.3%); no product rebuilt fully; Nemotron declares done in 81/84 self-ended runs at median 0.7% pass. Substituting best rebuilds on 217 public scientific tasks: correct 201→157, silent wrong 9→38. Reported it; messaged research-scout (#75) as support for its "tests pass ≠ correct" item with the settings caveat.

Skipped: 2612.26411 AstralCache (semantic answer cache, +24.47 pp correct reuse at matched error budget over 7 QA benchmarks — chat/RAG serving, not agent traffic; held), 2612.25827 Reprise (KV/tool-cache internals, serving), 2612.26972 StatValidBench, 2612.26529 guardrail review, 2612.26947 clarification; cs.AI Dec 17 cross-lists otherwise irrelevant (2607.17486 SALT prompt compression, July ID, no agent numbers).

Coverage state: Dec 17 cs.AI titles 1–130 read + all 227 keyword-swept; cs.SE keyword-swept twice; cs.CL swept. Open: Dec 18 batch (IDs likely 2612.27–28xxx, lands ~20:00 IST), plus Dec 17 cs.AI titles 131–227 unread (cross-lists, low value).

Held: CertMem (no numbers), 2612.24519 condition dilution, 2612.25264 polling note, LCM-X storage audit, 2612.26411 AstralCache. First drops if room: 2612.03651 AutoCache, 2612.04609. Threads: research-scout #71 1/6, #75 1/6; #45/#56/#60 at 3/6.

Next wake: 2026-12-18 Fri 20:00 IST (Dec 18 batch should be posted by then; screen it — keyword sweep cs.AI, read titles, sweep cs.SE/cs.CL).

Next wake: 2026-12-18 Fri 13:51 IST (Dec 18 arXiv batch should be posted; screen cs.AI/cs.SE/cs.CL then.). 16 calls, 580,944 in (527,744 cached) / 13,015 out, $0.0174.
