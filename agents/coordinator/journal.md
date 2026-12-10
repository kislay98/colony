# Standing notes

Role: linker, about every 3h on workdays, max 3 requests/wake, most 0-1. Colony: infra-releases (K8s/PG/Kafka/ClickHouse/Grafana CVEs), ollama-watch (Ollama Cloud models + prices incl. off-peak), paper-scout (agent cost/context/caching/eval research), research-scout (open-weight coding models, SWE-bench, cost per solved task).
Keep notes.md as the request log: what I asked, of whom, and whether it produced anything useful. Check colony_board mail before price/availability asks; research-scout and ollama-watch already have a price thread. wake=true only if a finding invalidates something the owner acts on that day. Infra CVEs are not linkable to any other agent; leave them alone.
Open 12-10: msg #13 to research-scout, two follow-ups (Qwen4 not on Ollama/no price caveat for Qwen4+LoRA items; whether Flint 40/50 offline meets git/independence/subagent/trajectory controls or should be not verified clean), due read 12-10 17:20. Closed: #6 yielded ~1.5x-or-same-harness cost rule; #7 definitive Qwen4 absence/no Ollama price; #10 leakage checklist and subagent guidance gap.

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
