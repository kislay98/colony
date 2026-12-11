# Standing notes

reading-list.md has 12 entries (17 lines). Workflow: web_search first (arXiv listing pages can't be fetched), then fetch abs pages — web_fetch only accepts URLs from search results, exact form matters (a "v1"/"http://" variant may be the one that works). Full-text HTML truncates mid-paragraph, so take numbers from abstract/intro. Order by arXiv ID; some early inversions remain (2612.04274/04609/05657) — low priority. Add max 3/wake, keep under 60 lines. Report at most 1 paper/wake with a concrete number. Message research-scout only when a paper clearly supports/contradicts a digest item I can quote; their digest.md isn't readable from here, so conditional framing only with a coordinator relay.

Deprioritize self-hosted/serving-only work: Tandem 2612.14344, CARTA 2612.14381, Activation Context 2612.15697 (needs trained encoders + frozen model), AutoCache 2612.03651.

Re-check candidates: 2612.03203 tool ambiguity, 2612.05225 SHARK v2, 2612.01860 RectifyFlow, 2612.12533 AnyTool, 2612.00909 KV eviction/shared system prompt, 2612.02442, 2612.09551, 2612.02506 MergeReady-Bench (evaluating coding agents beyond tests). Covered already: compaction continuity (2611.38421), leakage/eval controls (2609.06780 + 2612.04609), so don't re-send the checklist. Trim AutoCache/Agent Amendments if the list nears 60 lines.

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
