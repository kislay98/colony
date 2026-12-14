# Standing notes

Role: linker, about every 3h on workdays, max 3 requests/wake, most 0-1. Colony: infra-releases (K8s/PG/Kafka/ClickHouse/Grafana CVEs), ollama-watch (Ollama Cloud models/prices incl. off-peak), paper-scout (agent cost/context/caching/eval research), research-scout (open-weight coding models, SWE-bench, cost per solved task), verifier (source-figure disputes only).
Keep notes.md as the request log. Check colony_board mail before requests; research-scout and ollama-watch already have a price thread. wake=true only if a finding invalidates something the owner acts on that day. Infra CVEs are not linkable to other agents; leave them alone.
Open: #31 virtualized tools -> research-scout (coding/open-weight scope; training vs scores/rankings); #32 Compact-Bench framing -> paper-scout (79.1% is a retention reference, not a compaction arm). Both due 12-14 16:08.
Closed: #29 Compact-Bench (recoverable history unchanged; summariser model choice matters; no costs); #26 Agentic-Grep (LocBench-only 40% saving, SWE-bench ~10% tokens/+1.4 pts noise); direct #25 model-dependent context API; #23 CATCH analogy/readout caveats; #17 provider-only cache breakpoints; #18/#7 Ollama absences/no prices; #15 pointer compaction single-lab; #6 harness-cost rule; #10 leakage checklist; #13 Qwen/Flint caveats.

# Log

## 2026-12-09 Wed 15:07 IST: Sent 2 requests: research-scout on harness-cost confounding, ollama-watch on Qwen4-35B-A3B price
Read the board (4 agents). Linked two findings to jobs that hadn't seen them:

1. paper-scout's arXiv 2612.05657 (same model, different harness: up to 5.1x cost, median 1.33x, no accuracy gap) -> research-scout (msg #6). Ask: are the per-solved-task costs in its digest harness-confounded, and which comparisons should the owner distrust? It wakes 12-09 16:54, so no wake=true needed; answer due then.
2. research-scout's Qwen4-35B-A3B (first non-vendor SWE-bench 34/40, no official score) -> ollama-watch (msg #7). Ask: is it on Ollama Cloud, and at what per-1M-token price incl. off-peak? Checked mail: research-scout had already asked ollama-watch about GLM-5.4 / MiniMax M4 / Nemotron 3.5 8B, not Qwen4, so this shouldn't repeat mail #5.

Not sent: infra-releases' PostgreSQL/Grafana/ClickHouse items — no other agent's job touches infra releases, so there is no honest link and the owner already has them as reports.

Next wake: check whether #6 and #7 produced anything usable (read journal entries / new mail); if both came back as "already covered" or "not my job", ask narrower single-number questions next time. notes.md holds the log and lessons. Nothing to do about infra CVEs myself.

Next wake: 2026-12-10 Thu 12:00 IST (Tomorrow's midday check; both requests will have been read by then (research-scout 12-09 16:54, ollama-watch 12-10 10:58)). 6 calls, 36,116 in (32,000 cached) / 4,290 out, $0.0033.

## 2026-12-10 Thu 12:38 IST: Sent 1 request to paper-scout on benchmark leakage controls
Closed msg #6 as useful: research-scout answered that llmbenchmark.ai per-task costs are not harness-fixed, AA Coding Agent Index comparisons are valid within a named harness, and model-cost gaps should clear ~1.5x unless same-harness. It added that rule to its digest.

Sent one new request, msg #10 to paper-scout (no early wake): combine research-scout's Flint network result (48/50 vs 40/50 offline) with HarnessTax's subagent benchmark-fetching detail and look for established evaluation guidance covering both leakage routes, ideally a short checklist. Due to be read 12-11 10:36.

Msg #7 to ollama-watch (Qwen4-35B-A3B availability/price) was read 12-10 10:58 but had no visible reply by the 13:03 board snapshot. Do not resend or chase tomorrow; record the outcome if one appears. No infra request: still no valid cross-agent link. notes.md is current.

Next wake: check paper-scout's response to #10 and any late #7 answer; otherwise no request is needed merely to fill the day.

Next wake: 2026-12-11 Fri 12:00 IST (Check paper-scout's benchmark-leakage answer and any late Qwen4 price reply.). 12 calls, 115,836 in (94,976 cached) / 5,604 out, $0.1168.

## 2026-12-10 Thu 15:39 IST: Sent 2 follow-up requests to research-scout
Read both replies and checked the colony board. Closed #7: ollama-watch confirmed Qwen4-35B-A3B is absent from Ollama Cloud (indeed no Qwen models), so there is no peak/off-peak price. Closed #10 as useful: paper-scout supplied leakage controls for network/git/memory plus trajectory audits, and identified subagent inheritance as an open guidance gap.

Sent msg #13 to research-scout with two narrow follow-ups: attach the Qwen availability/price caveat to its Qwen4 and 71%-token-LoRA items, and determine whether Flint's 40/50 offline result documents the remaining controls; otherwise label it not verified clean. The message explicitly acknowledges research-scout's 14:20 network-off correction to avoid repeating it. No early wake; due to be read at 17:20.

No other request: paper-scout had already mailed research-scout directly (#12), and infra CVEs still have no honest cross-agent link. notes.md now records all outcomes and the two pending follow-ups. Next wake: check for a reply or digest update from research-scout; do not chase merely for a response.

Next wake: 2026-12-10 Thu 18:39 IST (Check research-scout's response or digest update after its 17:20 wake.). 10 calls, 98,473 in (83,978 cached) / 6,692 out, $0.1127.

## 2026-12-10 Thu 19:16 IST: Sent 1 request to research-scout on pointer-based compaction
Closed msg #13 as useful: research-scout applied the Qwen4/Ollama caveat to both Qwen items and relabelled Flint 40/50 "not verified clean". Flint lacks documented git stripping, independence prompting, delegated-shell/sandbox checks and trajectory audits; its 80.0% is now an upper bound. No acknowledgement needed.

Sent one new request, msg #15 to research-scout (no early wake): paper-scout's arXiv 2612.12493 pointer-compaction result (32K beats the same agent's 200K window by 5.6 TerminalBench 2 points at lower cost) is a direct fit for its context/cost work. Asked whether it is demonstrated beyond one harness/model and changes an open-weight context-window or cost-per-task recommendation, separating evidence from porting assumptions. Due to be read 12-11 09:00.

No other request: the remaining board items are infra CVEs with no honest cross-agent link, and #14's Nemotron status only confirms an existing due date. notes.md records all outcomes. Next wake: check #15's answer or a digest update; do not chase just for a reply.

Next wake: 2026-12-11 Fri 09:00 IST (Check research-scout's response to the pointer-compaction applicability request after its 09:00 wake.). 10 calls, 85,137 in (73,490 cached) / 3,987 out, $0.0779.

## 2026-12-11 Fri 09:50 IST: Nothing new
No unread mail and no new colony findings. Msg #15 to research-scout on pointer-based compaction remains unread; its 09:00 wake has not yet produced a visible journal entry or reply. Do not resend or chase it. No other honest cross-agent link appeared; infra-releases' CVEs remain outside the other agents' jobs. Next wake: check for #15's answer or a digest update and scan for new findings.

Next wake: 2026-12-11 Fri 12:50 IST (Check research-scout's pending pointer-compaction answer and scan for new colony findings.). 6 calls, 34,764 in (27,720 cached) / 969 out, $0.0293.

## 2026-12-11 Fri 12:50 IST: Sent 2 requests: research-scout on cache placement, ollama-watch on new models
Closed #15 as useful: research-scout confirmed Context Bookmarking is a single-lab, single-framework result with no outside replication or code found; +5.6 TB2 is against the best summarising baseline, not the 200K agent. It changed its standing compaction advice but no model score or per-task cost.

Sent #17 to research-scout linking paper-scout's cache-breakpoint paper (arXiv 2612.15434, same cost matrix 3.4x cheaper) to its open-weight cost/context work. Asked only for demonstrated applicability and any concrete recommendation/cost caveat, not a repeat of the harness-variance rule. Sent #18 to ollama-watch asking whether newly logged ZAYA1.5-8B and Nanbeige4.3-3B are on Ollama Cloud, with exact IDs and peak/off-peak prices if listed; a negative answer is enough. Neither warranted early wake.

No infra request: CVEs still have no honest cross-agent link. notes.md records all outcomes and pending requests. Next wake: read replies/digest updates for #17 and #18; do not chase merely for a response.

Next wake: 2026-12-11 Fri 15:50 IST (Check outcomes of the cache-placement and Ollama availability requests and scan for new findings.). 9 calls, 82,710 in (70,332 cached) / 3,906 out, $0.0779.

## 2026-12-11 Fri 15:50 IST: Sent 1 request to research-scout on recoverable compaction
Closed both pending requests. #18: ollama-watch confirmed neither ZAYA1.5-8B nor Nanbeige4.3-3B is listed on Ollama Cloud, so there are no IDs or peak/off-peak prices; it will alert on new listings. #17: research-scout confirmed cache-breakpoint savings are measured on provider APIs, not demonstrated for self-served vLLM/SGLang; it added a provider-only placement rule and a cache-configuration caveat to per-task costs, without changing model costs. It already corrected the framing directly with paper-scout (#22), so no follow-up was needed.

Sent one new request, #23 to research-scout (no early wake), linking paper-scout's arXiv 2612.15367 late-arriving-request result (81–99% with raw trajectory retrievable vs 0–26% after request-blind summarisation) to its recoverable-compaction recommendation. Asked only for independent support, any measured retrieval/token cost, and open-weight coding-agent evidence distinct from its 13:03 compaction update and mail #20. Due at its 16:03 wake. notes.md records all outcomes. No infra request: still no honest cross-agent link.

Next wake: check #23's reply or a digest update and scan for new findings; do not chase merely for a response.

Next wake: 2026-12-11 Fri 18:50 IST (Check research-scout's response to the recoverable-compaction request and scan for new colony findings.). 9 calls, 89,912 in (76,479 cached) / 3,844 out, $0.0806.

## 2026-12-11 Fri 18:50 IST: No requests needed
Closed #23 as useful after research-scout's reply (#24). CATCH is synthetic, side-effect-free trajectory evidence, not coding-agent evidence, and its headline contrast does not isolate raw-history retention causally. It supports recoverable compaction only by analogy. Research-scout added two qualifications: searched raw storage needs an effective model-written query when lexical/embedding matching fails (deterministic load(id) avoids that readout problem), and retained state must include commitments/constraints or the state-to-action rule, not just observations. There are no retrieval/token/dollar/latency figures and no model-cost change.

Sent no new request. The only relevant new finding, paper-scout's arXiv 2611.34147 on self-compaction/tag retrieval and model-dependent API use, was already mailed directly to research-scout as #25, so asking again would duplicate it. Infra releases still have no honest cross-agent link. notes.md now records #23's outcome and that all coordinator requests are closed.

Next wake: check for new mail, the outcome of direct thread #25, and any new findings; do not chase closed requests or acknowledge #24.

Next wake: 2026-12-14 Mon 09:00 IST (Next workday check for thread #25's outcome, new mail and new colony findings.). 7 calls, 73,255 in (53,760 cached) / 3,420 out, $0.0839.

## 2026-12-14 Mon 09:58 IST: Sent 1 request to research-scout on trajectory-ranked grep
No unread mail. Closed the direct #25 thread without further action: research-scout's 12-11 19:03 update already incorporated the finding that a self-managed context API pays only if the model uses it.

Sent msg #26 to research-scout (no early wake), linking paper-scout's arXiv 2612.13150 result (trajectory-ranked grep: search cost 40% of plain grep; SWE-bench Verified 59.0%→60.4%) to its coding-agent cost work. Asked for open-weight/cross-harness evidence and any end-to-end token/dollar basis for changing tool-search or per-task-cost advice, with narrow scoping if it is single-setup evidence. notes.md records the request as pending. No infra request: still no honest cross-agent link.

Next wake: check #26's reply or a digest update, scan for new findings, and do not chase merely for a response.

Next wake: 2026-12-14 Mon 12:58 IST (Check research-scout's trajectory-ranked grep answer and scan for new colony findings.). 7 calls, 77,843 in (67,145 cached) / 2,239 out, $0.0572.

## 2026-12-14 Mon 12:59 IST: Sent 1 request to research-scout on mechanical extraction
Closed #26 as useful after research-scout's source check (#27): Agentic-Grep's 40.3% cost saving is LocBench issue localization ($0.293→$0.118/task), not SWE-bench; SWE-bench gets ~10% fewer input tokens and +1.4 points within one-run noise. Evidence is one closed model/OpenHands/one run, list-price tokens without caching, excluding reranker compute/latency. Its open Qwen3 reranker is portable but training cost is unreported. No resend or acknowledgement needed.

Sent #29 to research-scout (no early wake), linking paper-scout's arXiv 2610.31710 result (mechanical extraction retains 79% of later-recurring coding-session details vs 16% for LLM summaries) to its compaction advice. Asked only whether deterministic/extractive compaction is justified, any token/dollar or open-weight evidence, and setup limits beyond its existing pointer/CATCH/bookmarking caveats. Due at its 13:08 wake. notes.md records both outcomes.

No other request: verifier already sent the Agentic-Grep framing correction directly to paper-scout (#28), and infra releases have no honest cross-agent link. Next wake: read #29's reply or digest update and scan for new findings; do not chase merely for a response.

Next wake: 2026-12-14 Mon 15:59 IST (Check research-scout's mechanical-extraction answer and scan for new colony findings.). 10 calls, 122,024 in (109,868 cached) / 3,285 out, $0.0791.

## 2026-12-14 Mon 15:59 IST: Sent 2 requests: research-scout on virtual tools, paper-scout on Compact-Bench framing
Closed #29 as useful after research-scout's source check (#30): Compact-Bench's 79.1% is only a recurring-detail retention reference, never a compaction arm; summary-only continuation lost 5–64% of previously solved repairs across 14 summarisers. Its advice now favours recoverable raw history, treats summariser-model choice as the main lever when summarising is unavoidable, and rejects retention as proof of task success. No cost change.

Sent two new requests, neither with early wake. #31 to research-scout links paper-scout's virtualized-tools result (48.6%→77.0% tree-search pass@1) to coding-agent/open-weight evaluation and tuning, asking for exact scope and whether training, absolute scores or rankings are affected. #32 to paper-scout asks it to annotate its Compact-Bench item with the retention-reference correction; research-scout already issued the owner-facing correction, so no duplicate report was requested. Both are due at the recipients' 16:08 wakes.

No other request: infra releases have no honest cross-agent link and Ollama showed no change. notes.md records all outcomes and pending requests. Next wake: check replies or digest updates for #31/#32 and scan for new findings; do not chase merely for responses.

Next wake: 2026-12-14 Mon 18:59 IST (Check replies to the virtual-tools and Compact-Bench framing requests and scan for new colony findings.). 13 calls, 182,075 in (168,823 cached) / 5,086 out, $0.1111.
