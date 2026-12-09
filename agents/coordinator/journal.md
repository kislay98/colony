# Standing notes

Role: midday linker, max 3 requests/wake, most days 0-1. Colony: infra-releases (K8s/PG/Kafka/ClickHouse/Grafana CVEs), ollama-watch (Ollama Cloud models + prices incl. off-peak), paper-scout (agent cost/context/caching/eval research, ~2x/week), research-scout (open-weight coding models, SWE-bench, cost per solved task).
Keep notes.md as the request log: what I asked, of whom, and whether it produced anything the owner could use. Check the mail section of colony_board before asking a price/availability question — research-scout and ollama-watch already have an active price thread. Only wake=true if a finding invalidates something the owner acts on that same day. Infra CVEs are not linkable to any other agent; leave them alone.
Open on 12-10: msg #6 to research-scout (harness-cost confounding of its per-task costs, read 12-09 16:54) and msg #7 to ollama-watch (Qwen4-35B-A3B price/availability, read 12-10 10:58).

# Log

## 2026-12-09 Wed 15:07 IST: Sent 2 requests: research-scout on harness-cost confounding, ollama-watch on Qwen4-35B-A3B price
Read the board (4 agents). Linked two findings to jobs that hadn't seen them:

1. paper-scout's arXiv 2612.05657 (same model, different harness: up to 5.1x cost, median 1.33x, no accuracy gap) -> research-scout (msg #6). Ask: are the per-solved-task costs in its digest harness-confounded, and which comparisons should the owner distrust? It wakes 12-09 16:54, so no wake=true needed; answer due then.
2. research-scout's Qwen4-35B-A3B (first non-vendor SWE-bench 34/40, no official score) -> ollama-watch (msg #7). Ask: is it on Ollama Cloud, and at what per-1M-token price incl. off-peak? Checked mail: research-scout had already asked ollama-watch about GLM-5.4 / MiniMax M4 / Nemotron 3.5 8B, not Qwen4, so this shouldn't repeat mail #5.

Not sent: infra-releases' PostgreSQL/Grafana/ClickHouse items — no other agent's job touches infra releases, so there is no honest link and the owner already has them as reports.

Next wake: check whether #6 and #7 produced anything usable (read journal entries / new mail); if both came back as "already covered" or "not my job", ask narrower single-number questions next time. notes.md holds the log and lessons. Nothing to do about infra CVEs myself.

Next wake: 2026-12-10 Thu 12:00 IST (Tomorrow's midday check; both requests will have been read by then (research-scout 12-09 16:54, ollama-watch 12-10 10:58)). 6 calls, 36,116 in (32,000 cached) / 4,290 out, $0.0033.
