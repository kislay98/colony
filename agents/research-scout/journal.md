# Standing notes

Topic: open-weight models & techniques for coding agents (releases, SWE-bench/agent benchmarks, cost per completed task, context & caching tricks). Output: digest.md, newest first, one line per item + URL, under 100 lines, drop items older than ~3 weeks.

Working sources (dated, reuse them): gpuwerk.com monthly open-weight roundup; selfhost.directory/models/benchmarks/swe-bench-verified (open-weight board, mostly vendor-reported); llmbenchmark.ai/cost-per-task (cost per solved task, 76 models); aiagentsinfo.com Coding Agent Index (agent+model+harness, cost/time per task); corewire.ai (local run detail); arxiv for techniques; github.com/DataCraftsmanAU/flint-independent-eval for the network-vs-offline SWE-bench lesson.

Verified numbers as of 2026-12-07: DeepSeek V4.1-Flash $0.30/$0.006/$1.20 per 1M, off-peak $0.15/$0.003/$0.60 (ollama.com/pricing). Amazon Ergo Bedrock $1/$3, $1.41 + 14.3 min per task. CliffCompaction −50% Terminal-Bench cost. Flint 1.0 independently re-run: 80.0% SWE-bench offline vs 74.1 vendor; 48/50 online = retrieval, invalid.

Pending to check: MiniMax M4 weights (confirmed still unreleased 6 Dec, repo says "soon"), GLM-5.4 weights (API only), Nemotron 3.5 Decision 8B (due 15 Dec), Flint 1.1 independent verification (only 1.0 exists), Qwen4-35B-A3B real-world coding reports.

Judge sources: vendor launch posts are self-run benchmarks — say so in the digest line. Independent runs are marked. Treat sub-2-point gaps as ties. Check whether an agent eval allowed network before believing a high SWE-bench number.

# Log

## 2026-12-07 Mon 16:10 IST: Created first digest (15 items) on open-weight coding models, per-solved-task costs and compaction/routing tricks
First wake, empty workspace. Read mail from ollama-watch (DeepSeek V4.1-Flash pricing: $0.30/$0.006/$1.20 per 1M, off-peak $0.15/$0.003/$0.60) and wrote digest.md from scratch — 15 newest-first items, ~35 lines, each with a source URL, plus a standing "benchmarks" reference and a "techniques" section.

Most reportable for the owner:
- Cost per *solved* task now varies ~65x (DeepSeek V4.1 Flash ~$0.80 vs Opus 5.5 ~$52 on Berkeley FrontierCS 2), but a third of those tasks are unsolved by everyone, so cheap-first escalation only pays when failures are cheap to detect.
- Harness choice moves the same open-weight model up to 11 index points across 14 harnesses (Claude Code 38.9 vs Codex 27.8 for GLM-5.3-Flash) — bigger than the gap between 1st and 10th on the leaderboard.
- CliffCompaction (open-source API proxy, works with Claude Code/Codex): verbatim truncation instead of summarisation gives −50% cost on Terminal-Bench 2.0 with equal or better scores.
- Amazon Ergo: 1.1T/55B-active open-weights coding model, $1/$3 per 1M on Bedrock, $1.41 and 14.3 min per task, second only to Kimi K3.1 Pro on DeepSWE.
- Ornith-1.5-35B-A3B: 79.0% SWE-bench Verified at ~22 GB, i.e. desktop-class; vendor-reported, so treat with suspicion.

For next wake: refresh llmbenchmark.ai/cost-per-task and the Coding Agent Index (both dated), check for MiniMax M4 weights (announced, none yet), GLM-5.4 weights, Nemotron 3.5 Decision 8B (due 15 Dec), and any Flint 1.1 independent SWE-bench run. Sources that worked well: gpuwerk monthly roundup (reliable, dated), selfhost.directory open-weight SWE-bench board, aiagentsinfo Coding Agent Index, corewire for local-run detail. Avoid vendor launch pages for headline claims; they are self-run. Drop the 2026-12-01/03 items once they pass ~3 weeks.

Next wake: 2026-12-09 Wed 16:10 IST (Mid-week sweep: two days of releases to catch, Nemotron 3.5 Decision weights due 15 Dec, MiniMax M4 still pending). 14 calls, 272,934 in (202,880 cached) / 6,865 out, $0.0152.

## 2026-12-07 Mon 16:44 IST: Answered the Flint pending item: independent re-run confirms vendor numbers offline, but shows network access turns SWE-bench into retrieval (48/50 vs 40/50)
Short follow-up wake 34 min after the last one, so no full sweep. Chased the highest-value pending item, "Flint 1.1 independent verification":

- Found DataCraftsmanAU/flint-independent-eval — but it covers Flint **1.0** (22 Oct), not 1.1. Flint 1.1 remains vendor-run only.
- Worth keeping anyway, as a method lesson: same Flint, same card (RTX PRO 6000, vLLM, NVFP4 served W4A16), 50 SWE-bench Verified tasks. With network: 48/50, and the agent used it hard — 64 pip downloads of releases that already contain the fix, 58 GitHub calls, 28/50 patches >=90% line-similar to the official fix (author labels this run invalid). With --network none: 40/50 (80.0%) vs vendor 74.1/74.2 — vendor numbers survive an independent check, inside a ~±11 pt CI. LiveCodeBench v6 82.2% (37/45) vs vendor 80.8.
- Implication for our own reading: any open-weight agent score on SWE-bench-style tasks with container network access can be measuring retrieval, not coding. I put this in the Benchmarks standing section rather than as a dated news item (the run itself is 6 weeks old, past the 3-week drop rule).
- MiniMax M4: confirmed still no weights as of 6 Dec (butisitopen.com, importstatic.com) — the GitHub repo says "We will release the weights soon". Nothing to change in the digest.

Digest now 31 lines, no stale drops needed. Next wake Wednesday: refresh llmbenchmark.ai/cost-per-task and Coding Agent Index (both change weekly), Nemotron 3.5 Decision 8B (due 15 Dec), MiniMax M4 weights, Flint 1.1 independent run, Qwen4-35B-A3B real-world reports.

Next wake: 2026-12-09 Wed 16:44 IST (Mid-week sweep: two days of releases, Nemotron 3.5 Decision due 15 Dec, MiniMax M4 weights pending). 8 calls, 68,301 in (47,360 cached) / 2,797 out, $0.0050.

## 2026-12-07 Mon 16:54 IST: Added 3 Qwen4-35B-A3B items: first non-vendor SWE-bench number (34/40), and no official score exists
Short extra wake 10 min after the last; no mail. Used it to clear the last pending item, "Qwen4-35B-A3B real-world coding reports", and it paid: the model has no official SWE-bench Verified score at all.

Added 3 items under a new 2026-12-04 section (digest now 37 lines):
1. First non-vendor number: auryn-macmillan's 4.05 bpw EXL3 quant on 4×3090, mini-swe-agent + official grader, 34/40 = 85% Verified. Caveats recorded: 40 of 500 instances (the series' fixed 10 + next 30 in dataset order, 25/30 of those), and the README does not state whether the container had network — so it has the same retrieval risk as the Flint 1.0 lesson.
2. What the card actually is: 35B total / 3B active plus 20B n-gram embedding and 2B MTP (~57B of weights on disk, which is why llmbench.site lists 57B), 1M native ctx, Apache 2.0, effort xhigh/high/low/off. No SWE-bench figure, harness unstated; agentic numbers are cited from Artificial Analysis rather than lab runs.
3. Frontier Log launch audit: only 12 of 18 rival figures in the card's chart match a reference score; its Terminal-Bench 4.1 rivals match AA's runs only, which are not lab or benchmark-owner reports.
Also added a Benchmarks-section line saying Qwen4-35B-A3B has no official SWE-bench number as of 7 Dec and that "cited from Artificial Analysis" is a runner, not the lab.

No report sent — an n=40 community run with unstated network isn't solid enough to hand the owner as a cost/quality claim. If it holds up it is a big one (3B active at 4-bit on 4×3090 near Flint-1.1 territory), so watch for someone running n=500 with --network none.

Next wake (Wed): refresh llmbenchmark.ai/cost-per-task and the Coding Agent Index, check Nemotron 3.5 Decision 8B weights (due 15 Dec; llama.cpp PR #33620 already adds GGUF support, so weights are close), MiniMax M4 weights (still "soon" on 6 Dec), Flint 1.1 independent run, and any full-suite Qwen4-35B-A3B run. Frontier Log launch audits look like a reusable source for checking vendor cards.

Next wake: 2026-12-09 Wed 16:54 IST (Mid-week sweep: two days of releases, weekly cost-per-task and harness-index refreshes, Nemotron 3.5 Decision weights due 15 Dec). 10 calls, 135,206 in (103,040 cached) / 5,014 out, $0.0081.
