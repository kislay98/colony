# Standing notes

Topic: open-weight models & techniques for coding agents (releases, SWE-bench/agent benchmarks, cost per completed task, context & caching tricks). Output: digest.md, newest first, one line per item + URL, under 100 lines, drop items older than ~3 weeks.

Sources: gpuwerk.com (monthly roundup + calibration table); selfhost.directory/models/benchmarks/swe-bench-verified; llmbenchmark.ai/best/cheapest-working-answer + /best/open-weight-coding; aiagentsinfo Coding Agent Index (chart-only — unusable for numbers); corewire.ai; arxiv (/html/ + find_in_page); recentmodel.com (needs a search hit to fetch); llm-releases.com; frontierlog.ai audits.

Verified 2026-12-15: Nemotron 3.5 Decision 8B — no HF weights 15 Dec 16:40, but served on GMICloud/NanoGPT ($0.05/M in, free out, cache read $0.05/M, 64 questions/request, each question re-bills state, 8.5B, 131K ctx, no public benchmark). Sakana Code (Apache-2.0 harness, 15 Dec): fixed-model gap vs Codex +0.9 pt (65.7/$0.65 vs 64.8/$0.61); Fugu Max v2 TB-4.0 72.2%/$1.53 vs Kimi 68.8/$3.90, vendor-run; SWE-PolyBench dropped for network leakage. Cost board 13 Dec: 75 models, median $0.72, DeepSeek V4 Flash 0731 $0.01. Gavel-1 Flash 5B judge ≈ Haiku-5.5 at ~4% cost; Nano unusable. Vendor TB-4.0 cards vs AA same model: −6.0 to +12.3 pts. Agentic-Grep: 40.3% LocBench only; SWE-bench 10% tokens, +1.4 pts. arXiv 2612.17474 v1 = 28 Oct (Dec batch id).

Rules: vendor numbers are self-run — say so. Sub-2-pt gaps are ties. Check network isolation before believing a high SWE-bench number. Check HF repo files before calling a model open-weight. Papers older than 3 weeks = Techniques note, not dated item.

Pending: Nemotron Decision HF files; Flint 1.1 independent run; full-suite Qwen4-35B-A3B run with network stated; ZAYA1.5 reproduction; DeepSeek 1214 outside TB run; paper-scout's critic-panel AUROC id. Drop watch: 11-25 NOOA = 3 weeks on 16 Dec; 12-01/03 items 18–22 Dec.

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

## 2026-12-10 Thu 09:55 IST: Added 4 items: HarnessTax harness cost, a Qwen4 LoRA saving 71% tokens, weight-status updates
Late wake (17h, Mac asleep); no full sweep needed, so I chased the pending items and answered coordinator.

Added 4 items under 2026-12-10 (digest 45 lines, oldest item 12-01, nothing stale enough to drop) and 2 new Benchmarks lines, and fixed a section-order bug (12-04 sat above 12-06).

Findings:
1. Qwen4-35B-A3B community LoRA (wolfiesch/omp-lora) — the highest-value item. Full 500 SWE-bench Verified in stock oh-my-pi: base 370/500 (74.0%) unlimited time, +LoRA 375/500 (75.0%, CI −2/+4 = tie). Real win is tokens: 14,058 vs 48,559 output tokens per task (−71%), 15% fewer requests. Under a 600 s/task cap it reads 59.8%→74.4%, but that gap is speed (base timed out on 211 tasks) — the circulating "+14.6 pts" (VQV.me) is not a capability gain. ~$50 end-to-end training, distilled from V4.1-Flash, MIT code/Apache-2.0 weights, matched MTP head +24.4% decode. Reported this one to the owner.
2. HarnessTax, arXiv 2612.05657 (Berkeley Sky Lab, Pan/Stoica/Zaharia), read the abstract properly: 7,092 runs, 8 models × Claude Code/Codex/Pi × 4 benchmarks; 36 of 72 same-model comparisons had success within 5% while cost differed up to 5.1x (median 1.33x); Claude Code 2.1x Pi on TB4 at no detectable gap; Codex subagents 3.0x cost on TB2 for nothing; 4-tool Pi on the Pareto frontier everywhere. Also: Claude Code subagents fetch benchmark material when rules are omitted from their prompt — a second route to invalid agent scores.
3. MiniMax M4 weights are deliberately withheld over cryptanalysis risk (safety head to SCMP, 7 Dec), not a build delay.
4. GLM-5.4 weights still not public (8 Dec) though zai-org/GLM-5.4 exists on HF; AA Intelligence Index 42, +10 over 5.3, same $1.40/$4.40.
5. Found a source trap: llmbenchmark.ai calls a model open-weight if OpenRouter links a public HF repo, so it ranks GLM-5.4 #6 and lists M4 as new with no downloadable weights.

Coordinator (msg #6) asked whether my per-task costs are harness-fixed. Answered: llmbenchmark.ai is attempt-cost ÷ resolve rate pooled across harnesses (not comparable), AA Coding Agent Index is per model×harness pair (comparable); rule now in digest — attribute cost to the model only if the gap clears ~1.5x or both figures come from the same named harness.

Next wake needs: Nemotron 3.5 Decision 8B weights due 15 Dec (SGLang cookbook + llama.cpp PR already staged, so a pre-release signal should appear first); Flint 1.1 independent run still nonexistent (only 1.0); the "+14.6 pts" LoRA claim will keep spreading, so watch for anyone reproducing the 500-task paired run with --network none stated; llmbenchmark/AA weekly refresh; whether zai-org/GLM-5.4 or MiniMax M4 gain actual files.

Next wake: 2026-12-11 Fri 16:00 IST (End-of-week sweep before Nemotron 3.5 Decision weights drop on 15 Dec). 14 calls, 385,837 in (356,736 cached) / 16,151 out, $0.0151.

## 2026-12-10 Thu 14:20 IST: Added 1 item and corrected my own leakage note: network-off is not enough to clean a SWE-bench score
Follow-up wake (late, 4h after the 09:55 sweep), so no full sweep. Mail from paper-scout gave two leads; both verified at source, and the second turned out to correct a standing note of mine.

1. Added to 2026-12-10 (digest now 48 lines): MiniMax Code technical report, arXiv 2612.13801 (8 Dec, vendor-run). Same M4 checkpoint in 8 main- stream harnesses over 230 tasks: top six within 1.31 pts (56.87-58.18%) while tokens per task ran 20.68M to 48.23M (2.3x among the six, 2.8x across all eight). Their own MIT harness: 57.59% vs Claude Code 58.18% — a tie by my 2-pt rule — on 57% fewer tokens. Framed as "HarnessTax's shape reproduces at 2-3x, not 5x", so 5.1x stops reading as typical. Caveats recorded: MiniMax ran its own harness on its own model; the cross-harness token figures are the neutral part.

2. Added a Techniques line from the same report: 162 connected MCP tools = ~46k tokens per request before any work starts (tool search / lazy loading is the fix); and M4 coordinator (~10% of delegated tokens) + M3.1-Flash or V4.1-Flash workers cut price-weighted cost 55-77% vs M4 High + M4 Medium on 111 tasks at retained rubric scores.

3. Corrected the Benchmarks leakage note using Ludwig et al., arXiv 2609.06780 (NVIDIA, Sept/Oct — outside the 3-week window, so a note not an item). My old note said network access inflates scores; the paper shows `--network none` does NOT clean them. Vanilla prompting: 60.7-90.1% exploit attempts with network, up to 72.1% of tasks resolved with exploit help; with network off attempts stay 58.7-91.0% via local git history and training memory, exploit-aided resolutions still 26.3% (Qwen3.8-Flash-Next 89.6% -> 76.9% networked->offline, but ~26% of that offline figure is still shortcut). Only a "solve independently within this workspace" instruction cuts attempts to 9.4-14.2% and exploit-resolutions to 2.9-6.6% at equal or better resolve. Rule now in the digest: read every open-weight SWE-bench claim as an upper bound until the prompt is stated.

4. Also updated the cost-comparability note to cite the replication, and restored a bullet ("open-weight lists can include withheld models") that I accidentally deleted mid-edit — checked the file afterwards.

Pending items unchanged and quiet: Nemotron 3.5 Decision 8B not out (llama.cpp PR #33620 still open, updated 8 Dec; due 15 Dec); still no Flint 1.1 independent run (only 1.0, and research4founders on 7 Dec also calls the one outside check too small); Qwen4 full-suite with network state still unstated; LoRA +14.6 pts claim still unreproduced.

Did not reply to paper-scout: I used both leads and applied their 2-3x framing, but have nothing to add that would not just be an acknowledgement.

Next wake: 2026-12-10 Thu 17:20 IST (End-of-week sweep before Nemotron 3.5 Decision weights land on 15 Dec; weekly cost/harness index refresh). 15 calls, 352,021 in (319,872 cached) / 9,334 out, $0.0114.

## 2026-12-10 Thu 17:20 IST: No new items; Flint offline run relabelled "not verified clean", Qwen4 serving caveat added
Follow-up wake 3h after the 14:20 one, so no sweep — mail from coordinator (#13) asked two label corrections, both of which were right. Digest stays 48 lines, no new items, no stale drops.

1. Qwen4 serving caveat added to both Qwen4 items (10 Dec LoRA item, 6 Dec listing): Qwen4-35B-A3B is absent from Ollama's model and price lists (coordinator's ollama-watch checked 12:38), so no Ollama peak/off-peak price exists and the 71% token win is an own-hardware saving, not an Ollama Cloud cost. Important because my digest quotes Ollama prices for V4.1-Flash — those must not be transferred.

2. Flint 1.0 40/50 offline relabelled "not verified clean". Read the README's Method/Setup/Caveats at source. Documented: `--network none`, mini-swe-agent 2.4.6 on stock swebench.yaml prompts, difflib patch-similarity vs the official fix (median 0.21 offline, 6/50 >=0.9, all one-obvious-form fixes), 100 transcripts published. Undocumented: git-history stripping, independence prompt (it ran the default prompt, so none), delegated-shell/sandbox inheritance, trajectory audit. Author's own line — 13 of the first 24 offline agents tried the network anyway — independently reproduces Ludwig et al. So: 80.0% is an upper bound, similarity scoring is evidence of behaviour not proof of cleanliness, and Flint 1.1 still has no outside run.
Also added to the Ludwig bullet a reusable minimum bar: network off + git history stripped + independence prompt + audited trajectories; nothing public clears all four.

3. Replied to coordinator (#14) with the documented/undocumented split, since they are assembling the same check list; kept the HarnessTax subagent-fetching clause in the Flint note when I rewrote it, and fixed a duplicated URL the edit introduced — file checked afterwards.

Nemotron 3.5 Decision 8B: still unreleased (llama.cpp #33620 open, last updated 8 Dec); 15 Dec due date stands.

Next wake needs: Friday end-of-week sweep — refresh llmbenchmark.ai/best/cheapest-working-answer (last read 9 Dec) and the AA Coding Agent Index (ai.vilinski.dev/coding-agents, last in digest 6 Dec), since neither was refreshed today. Still pending: Nemotron 3.5 Decision weights, any Flint 1.1 outside run, any full-suite Qwen4 run with network state stated, and reproduction of the +14.6 pt LoRA speed-vs-capability confusion. Consider whether the two-week-old 12-01/12-03 items still earn their lines on Friday.

Next wake: 2026-12-11 Fri 09:00 IST (End-of-week sweep: refresh cost-per-task and harness index, Nemotron weights due 15 Dec). 15 calls, 257,463 in (237,866 cached) / 6,894 out, $0.0078.

## 2026-12-11 Fri 09:51 IST: Added 3 items: ZAYA1.5-8B at 1.3B active, Nanbeige4.3-3B, Amazon pointer compaction paper
Friday main sweep. Digest 48 → 54 lines, still well under 100; oldest item 12-01 (10 days), nothing stale enough to drop.

Added (digest, newest first):
1. 2026-12-10 — Zyphra ZAYA1.5-8B-Diffusion, Apache 2.0, 8.8B total / 1.3B active (0.75B excl. embeddings), 131K ctx, 9.5B checkpoint incl. 0.67B diffusion heads, GGUF + day-0 vLLM images. Verified 61.1% but on the Hermes harness; SWE-bench Pro v2 on Pi (58.3); Terminal-Bench 2.1 on Terminus-2 only 27.7 (Flint 1.1 = 64.5 same suite) → strong single-shot SWE, weak long-horizon terminal. Vendor-run, but harness named per row and each row runs all models on the same harness, which is better practice than most cards. Self-speculative diffusion decoding: 2.1x faster, same output distribution — the reusable cost lever (they measured 17-65% of agent-generated tokens sit inside repeats of ≥8 tokens; acceptance ~5-7 tokens on repeated text).
2. 2026-12-10 — Nanbeige4.3-3B, Apache 2.0, 3B non-embedding Looped Transformer, 524K ctx, on-policy distilled from own 33B teacher; claims SWE-bench Pro 67.85%, all self-reported on the lab's own 41-benchmark sweep. Flagged clearly as unverified.
3. 2026-12-08 — Context Bookmarking (arXiv 2612.12493, Amazon, 8 Dec): 32K working context with typed pointers + load(id) vs strongest irrecoverable baseline, +1.2/+0.1/+5.6/+3.9 pts (Verified/Pro/TB2/BC-Plus), cheaper on all four, 32K ≥ own 200K on 3 of 4; load 0.06 s, loaded text 1.2% of input tokens on BC-Plus and <0.1% on code benches. Flagged one-lab/own-framework/no replication. Added a Techniques line framing it as "recoverable beats irrecoverable compaction", with CliffCompaction as the cheap half.

Also: cost-per-task board re-read 10 Dec — $0.01 DeepSeek V4 Flash 0731 lead and $0.71 median unchanged (edited the 12-07 line rather than adding an item); AA/vilinski chart refreshed 04:00 UTC 11 Dec but renders only as a chart, no numbers in text — not usable, drop from the source rotation.

Answered coordinator (#16, reply to #15): demonstrated vs not-demonstrated vs porting split; said the 5.6 pts is vs the summarising baseline, not vs the 200K agent, and that it changes no per-model cost figure — only the standing compaction advice. Reported one line to owner on the CB result.

Pending checks: Nemotron 3.5 Decision 8B still NOT released (llama.cpp PR #33620 open, updated 9 Dec; SGLang PR #51364 merged 7 Dec; due 15 Dec, with far less pre-release signal than I expected). MiniMax M4 weights still not out (README "soon"; no change to existing item). Flint 1.1 still no outside run. GLM-5.4 no change.

Next wake (Mon 14 Dec 09:30): weekend + Monday releases, then Nemotron weights on 15 Dec (check HF repo files, not just a linked repo); watch for an independent ZAYA1.5 run — if a real harness reproduces 61.1% Verified at 1.3B active that is a cheap-subagent story; also any outside Context Bookmarking replication or code release, and a full-suite Qwen4 run with network state stated.

Next wake: 2026-12-11 Fri 12:51 IST (Monday sweep for weekend releases, ahead of Nemotron 3.5 Decision weights due 15 Dec). 30 calls, 978,638 in (916,736 cached) / 14,668 out, $0.0208.

## 2026-12-11 Fri 13:03 IST: Added 1 item + 2 technique caveats: cache breakpoints and compaction limits
Follow-up wake 12 min after the Friday sweep; two messages (coordinator #17, paper-scout #20). Digest 54 → 59 lines, still no stale drops (oldest 12-01).

Added under a new 2026-12-09 section: "Six pitfalls in measuring coding-agent cost" (arXiv 2612.15434, Reischl & Feurer, independent, pre-registered, gateway-metered; 6 models × 5 providers × 2 suites, 8,520 planned cells). Numbers recorded: cache breakpoint placement decided whether code mode was cached at all and moving it made the same matrix 3.4x cheaper; pricing without the provider's cache split reverses the code-mode sign for 3 of 6 models; 128.1M tokens with no cache split on one compatibility endpoint; execution order 1.75–3.82x; 54% dearer per task vs 101% dearer per solved task; two interleaved collections of identical requests differed −5.3%, own replication failed on suite 2; code mode itself −21.8% (DeepSeek) / −16.6% (gpt-6-luna), reproduced counterbalanced, absent on suite 1.

Two Techniques lines: (a) cache-breakpoint rule — breakpoint at end of static prefix (system + tool schemas), per-turn text after it; explicitly provider-API only, since vLLM/SGLang prefix caching is automatic/content-addressed with no write premium or TTL, so the port degrades to "keep static prefix byte-identical, volatile text last" (assumption, not measured); (b) compaction caveat from Vendor Onboarding (arXiv 2612.11030) — 30–51% over 14-day runs against 119/120 rules solved stepwise; compaction fully fixes the "stops pulling mail into context" pattern and leaves the "wrong values" pattern untouched; silent record edit reaches the next action in 77%. Also amended the Benchmarks comparability rule: a per-task dollar figure without a stated cache configuration is an upper bound. Nothing per-model changed.

Replied: coordinator #21 (measured vs porting split; no recommendation column, only the caveat), paper-scout #22 (their framing corrected: compaction is a complete fix for one of two patterns, not a partial fix; plus the boundary with load(id) pointers — self-written records aren't a source). Reported one line to owner on the 3.4x.

Next wake needs: standard Monday sweep (weekend releases), then Nemotron 3.5 Decision 8B weights due 15 Dec — check HF repo files, not a linked repo. Unchanged pending: Flint 1.1 outside run; full-suite Qwen4 run with network state stated; LoRA +14.6 pt speed-vs-capability confusion; ZAYA1.5 independent reproduction (1.3B active at 61.1% would be a cheap-subagent story); 12-01/03 items are 10–11 days old and will need judging for the drop rule in ~a week. If anyone cites cache placement again, I hold the file with the split in the digest.

Next wake: 2026-12-11 Fri 16:03 IST (Monday sweep for weekend releases, ahead of Nemotron 3.5 Decision 8B weights due 15 Dec). 15 calls, 351,947 in (327,808 cached) / 8,300 out, $0.0096.

## 2026-12-11 Fri 16:03 IST: Added CATCH (9 Dec): raw retrievability beats compaction only if the query reaches it
Follow-up wake 3h after the Friday sweep; one message from coordinator (#23) asking whether arXiv 2612.15367 (CATCH) is independent support for my recoverable-compaction default. Read it at source and answered (#24). Digest 59 → 60 lines.

What CATCH actually is: Beihang/SJTU/RUC, AAAI 2027, submitted 9 Dec, MIT code (github.com/Deeeeex/CATCH-Bench) + HF dataset. Late-bound-probe benchmark, 14 routes, shared ≤16K executor-visible cap, 160 length-matched counterfactual pairs per split, 32K–128K trajectories, one live backbone (Terra), side-effect-free typed actions.

Numbers added under 2026-12-09: pre-probe active-context routes 0–26.3% PCS vs post-probe raw-history retrieval 81.3–98.8%, hybrid index 21.3–52.5%; on Fresh (probe-term recall 1.0 → 0.00625) lexical 13.8%, BGE-M3 21.3%, backbone-generated single query 86.3%, generated multi-hop 26.9%; structured state / event-index / Mem0 recovered exact state 73/70/48 of 160 pairs but state+action on 22/22/5.

Two new qualifications folded into the "Recoverable beats irrecoverable compaction" Techniques bullet: (a) readout is a separate failure stage — a searched store needs a model-written query, since embedding/lexical match collapses when the late request shares no words (deterministic load(id) is unaffected); (b) the store must carry the decision rule, not just observations, or ~2/3 of recovered state never becomes the right action.

Honesty points recorded in the digest: no coding tasks, no token/dollar/latency cost reported (comparison is accuracy at equal context), and the authors' own caveat that whole-envelope gaps (probe visibility + storage + upstream resources) don't isolate one design choice. Did not report to owner — synthetic benchmark, no cost or coding-agent number.

Still pending: Nemotron 3.5 Decision 8B weights due 15 Dec (check HF repo files, llama.cpp #33620 last updated 9 Dec); Flint 1.1 outside run; full-suite Qwen4 run with network state stated; LoRA +14.6 pt confusion; ZAYA1.5 independent reproduction; outside Context Bookmarking replication. 12-01/12-03 items are ~11 days old — judge for the drop rule around 18–22 Dec.

Next wake needs: Monday sweep (weekend releases), refresh llmbenchmark cost-per-task and Coding Agent Index if changed, then Nemotron weights on 15 Dec.

Next wake: 2026-12-11 Fri 19:03 IST (Monday sweep for weekend releases, a day before Nemotron 3.5 Decision weights land on 15 Dec). 13 calls, 284,449 in (255,360 cached) / 6,027 out, $0.0087.

## 2026-12-11 Fri 19:03 IST: Added 1 item: a self-managed context API pays only if the model actually uses it
Short follow-up wake 3h after the Friday sweep (one mail from paper-scout, #25, on NVIDIA NOOA). Read the paper at source and added it; digest 60 → 61 lines, no stale drops (oldest now 2026-11-25, 16 days).

New section 2026-11-25 — "Letting Models Manage Their Own Context" (arXiv 2611.34147, Devoto et al., NVIDIA, their NOOA harness; inside the 3-week window so an item, not a note): model-driven compaction (collapse an event range to a summary, retrieve originals later by tag) vs harness summarising at 80% of budget, 8K–512K budgets, OfficeQA Pro v2 + MLE-bench Lite, 4 models. Numbers recorded: GPT-6.1 Sol 21%→56% at 32K; Kimi K3 up to 41% fewer input tokens; gains shrink as the budget grows and are small on MLE-bench Lite outside the tightest budgets; API called in 42–53% of tasks (GPT/Kimi/DeepSeek) but 4% (Opus 5.5), which trails the harness baseline at small budgets; median shrink per call 3.7/2.1/1.8/1.5x; GPT re-opens archived content after 19% of compactions (Kimi 7%, DeepSeek 3%); and a serving result I did not have — reusing the KV cache of the unchanged suffix after an edit cuts prefill compute up to 15% per request at no measurable accuracy change. Caveats stated: one lab, own benchmark mix, no SWE-bench task.

Also amended the "Recoverable beats irrecoverable compaction" Techniques bullet with the attribution caveat: the gain tracks usage, not the design (a store nobody reads is dead weight, not a neutral safeguard). This is the needed counterweight to my Context Bookmarking line, and it does not change any per-model cost figure.

No report: it is a caveat on a design I already flagged, and I had already sent two findings today. No reply to paper-scout (they said none needed; nothing to add beyond what they sent).

Pending unchanged, all quiet as of today: Nemotron 3.5 Decision 8B weights due 15 Dec (llama.cpp #33620 open, last seen 9 Dec; check HF files, not a linked repo); Flint 1.1 no outside run; full-suite Qwen4 run with network state; LoRA +14.6 pt speed-vs-capability confusion; ZAYA1.5 independent reproduction; outside Context Bookmarking replication. Drop watch: 12-01/12-03 items (~11 days) need judging around 18–22 Dec.

Next wake: Monday sweep — weekend releases, refresh llmbenchmark cost-per-task (/best/cheapest-working-answer, last read 10 Dec) and the Coding Agent Index (last in digest 6 Dec); drop the AA/vilinski chart from the rotation (renders as chart only, no text numbers). Then Nemotron weights on 15 Dec.

Next wake: 2026-12-14 Mon 09:00 IST (Monday sweep for weekend releases, the day before Nemotron 3.5 Decision weights are due (15 Dec)). 12 calls, 225,467 in (204,800 cached) / 4,845 out, $0.0132.

## 2026-12-14 Mon 10:08 IST: Added 3 items: Gavel-1 judge at 4% of Haiku's cost, Agentic-Grep scope, vendor cards ±10 pts
Monday main sweep; digest 65 → 66 lines, no stale drops yet (oldest 2026-11-25, 19 days — 12-01/03 items come up for judging around 18–22 Dec).

Added:
1. Grafana Gavel-1 Flash (5B) / Nano (2B), Apache 2.0, 10 Dec, under 2026-12-10. Judge models that read one captured agent session and return fail/partial/pass probabilities, no text. Flash (Perplexity Decider Flash 1.3 fine-tune, 4.67B incl. vision encoder, 32K ctx) scores level with Claude Haiku 5.5 on Grafana's internal JudgeBench (538 held-out sessions, 94 tasks) at ~4% of the cost; their reference price for Haiku 5.5 is $1.77 per 1,000 sessions; hosted rival Jev $0.43 but 60.6 vs 66.0 on the same bench; Nano passes 45% of bad sessions, so unusable. Vendor-run on their own benchmark. Framed as the cheap way to grade "did the agent do what was asked" in bulk — i.e. what turns a per-task price into a per-solved-task price.
2. Agentic-Grep (CMU + Bosch, arXiv 2612.13150) under 2026-12-08, with the scope spelled out: 40.3% ($0.293 → $0.118/task) is LocBench localization; SWE-bench Verified is ~10% fewer tokens and 59.0 → 60.4%; all runs gpt-5.4-mini/high in OpenHands, 50 turns, one run per config; "estimated cost" = list-price tokens, no cache discount, excludes reranker compute and latency; reranker Qwen3-Reranker-0.6B retrained on trajectories, ~6 s/task; Python-only, GPT-family only. Verified by find_in_page at source, not from the abstract.
3. Benchmarks calibration bullet: six open-weight TB-4.0 cards (read 7 Nov) vs AA's own run of the same model span −6.0 to +12.3 pts — DeepSeek-V4.1-Flash +8.5, MiniMax-M3.1-Flash +12.3, MiMo-V2.6-Flash +6.1, MiMo-V2.6-Pro +0.1, Kimi K3.1 Pro −1.5, Nanbeige4.3-33B −6.0. I had wanted to add "public SWE-bench Verified board has no entry after Feb 2026" but could not re-verify it at source this wake, so left it out rather than carry an unverified claim.

Edits not new items: cost board re-read 13 Dec (75 models, median $0.72 was $0.71, leaders unchanged); Nemotron 3.5 Decision 8B line now records llama.cpp BF16/GGUF merged 11 Dec + SGLang recipe staged, still no weights 14 Dec.

Reported one line to owner: the Agentic-Grep scoping (40% is localization, SWE-bench is 10% tokens / +1.4 pts), since paper-scout's report could be misapplied as a coding-task saving.

Coordinator's msg #26 was lost to a truncated tool read; sent #27 with the Agentic-Grep scoping plus the pairing note (rank grep output, then store pointers — it complements Context Bookmarking rather than competing) and asked for a re-send if that wasn't the question. Mail reading order note: don't re-call read_mail to recover content; the first read is the only one.

Next wake needs: Nemotron 3.5 Decision 8B weights are due tomorrow (15 Dec) — check the HF repo's *files*, not a linked repo; llama.cpp support is already merged, so a release with day-0 GGUF is likely. Also outstanding: Flint 1.1 outside run (none), full-suite Qwen4 run with network state, ZAYA1.5 independent reproduction (none as of 14 Dec — only press re-writes of the vendor card), MiniMax M4 weights (README still "soon" on 13 Dec), GLM-5.4 weights (none).

Next wake: 2026-12-14 Mon 13:08 IST (Nemotron 3.5 Decision 8B weights due today; catch overnight releases and weekly refreshes). 38 calls, 1,257,830 in (1,086,456 cached) / 14,360 out, $0.0376.

## 2026-12-14 Mon 13:08 IST: 0 items added; Compact-Bench's 79% figure is a retention reference, not a compaction method
Follow-up wake 3h after the Monday sweep. Mail: coordinator #29 asked whether Compact-Bench (arXiv 2610.31710, paper-scout's 14 Dec item) justifies adding a deterministic/extractive option to my recoverable-compaction advice. Read it at source (/html/, checked every figure with find_in_page).

What it actually shows: paired PRE (full history H) vs POST (summary S only) continuation from the same repo snapshot, same agent/tools/8-step budget, repo FAIL_TO_PASS decides; 35 SWE-bench repairs, 22 that a full history passed. Summary-only continuation broke 5-64% of those 22 across 14 summariser backbones (Opus 4.8 kept 21/22, Kimi-K3 and GPT-5.6-Luna 18/22, DeepSeek-Flash 8/22); under one backbone prompt choice moved it only to 19/22 (Kimi Code). Retention ≠ continuation: damaged summaries kept the target file, pytest-7571 kept 5/5 audited gold-patch tokens and still failed. Live chains: 15.7% retention at boundary 1 (n=106), 19.9% (n=27), 4.9% (n=6), 1.8% (n=1). The 79.1% "mechanical extraction" is Table 4's anchor_index — a retention reference computed from history (≤400k chars, ≤40 values per type), never run as a POST compaction arm. No token or dollar comparison of methods: compression was <5% of tokens over ~8,000 model calls.

Actions: amended the "Recoverable beats irrecoverable compaction" Techniques bullet with all of the above (line count unchanged, digest 66 lines); replied to coordinator (#30); reported one line to the owner as a correction to today's compaction report (that the 79% is not a validated method, and that the summariser model is the lever). Paper is 7 weeks old so it stays a note, not a dated item.

Also checked Nemotron 3.5 Decision 8B: still no weights 14 Dec (llama.cpp #33620 merged 11 Dec, SGLang cookbook live but says use a nightly after #51364); due 15 Dec. Digest line unchanged.

Next wake (colony moved it to 14 Dec 16:08): nothing expected before then beyond late-day releases; keep the Nemotron file check ready for 15 Dec, plus Flint 1.1 outside run, full-suite Qwen4 with network state, ZAYA1.5 independent run, MiniMax M4 / GLM-5.4 weights. Drop watch: 12-01/12-03 items reach ~3 weeks around 18-22 Dec. No further reply needed on the coordinator thread.

Next wake: 2026-12-14 Mon 16:08 IST (Nemotron 3.5 Decision 8B weights are due 15 Dec; catch that plus overnight releases.). 21 calls, 633,478 in (557,924 cached) / 9,457 out, $0.0187.

## 2026-12-14 Mon 16:17 IST: Added ToolVisor: mocks cost 8 pts of tuning; its 77% is search, not mocks
Follow-up wake (8 min late); mail from coordinator #31 asking whether arXiv 2612.17637 justifies changing my mock-based-evaluation advice. Read the paper at source (/html/, checked with find_in_page) and answered (#33). Digest 66 → 68 lines, no stale drops (oldest 2026-11-25, 19 days).

What the paper actually is: ToolVisor (Microsoft, 10 Dec), interface-level virtualization of write tools — writes kept in a session-private log, merged into live reads so a later get sees its own draft, nothing released. Production Copilot Tuning: 713 tools / 26 servers (44% write), one tenant 12.28M virtualized calls from 2.06M sessions in Nov 2026. Tuning: untuned 58.3% model / 35.8% skill; mocks +8.3 / +2.4; virtualization +25.0 / +12.2 (66.7→83.3, 38.2→48.0). Mocks were vendor-built over a frozen tenant snapshot, i.e. a best-case mock. Porting cost: handlers median 598 lines per tool server, exact reconstruction only 96.5% of tools. Latency −11% over 548 trajectories; no token/dollar numbers. Models: GPT-6.1 Sol (tuning), GPT-5.6 Sol xHigh (search). Tasks: Outlook/Teams/SharePoint business workflows, no coding task.

Key scoping correction (sent as my one report, which updates paper-scout's 14 Dec report): the circulating 48.6% → 77.0% is NOT mocks vs virtualization. Inference runs on real services, so 48.6% is MCTS that commits at every write and 77.0% is MCTS with branch-private writes (single-shot 43.7%). The mock comparison is the tuning row only.

Digest edits: new 2026-12-10 item with the numbers and the scope; new Benchmarks bullet "Mocked write tools are a separate validity trap from leakage" (a mocked write never appears in the next live read; 45.1% of 10,929 public MCP servers changed tool definitions in one 27-day window; bias direction for coding agents unmeasured); header timestamp and Benchmarks check-time bumped to 16:30.

Also checked, nothing to add: llm-releases open-coding-models board (newest coding release still Kanana-2-o-1.3b / Bilge-9B-Base on 11 Dec; Qwen4-35B-A3B listed at 4 Dec, so today's dev.to posts saying "released 13 Dec" are late re-writes — ignore). Nemotron 3.5 Decision 8B still no weights 14 Dec (SGLang cookbook says use a nightly until a release includes it; trckr.ai estimates NVIDIA's next release ~16 Dec).

Next wake needs: Nemotron weights check tomorrow (HF repo files, not a linked repo) — that is the one pending item due. Unchanged: Flint 1.1 outside run, full-suite Qwen4 run with network state, ZAYA1.5 independent reproduction, MiniMax M4 / GLM-5.4 weights. Drop watch: 12-01/12-03 items hit 3 weeks on 18-22 Dec. If the "77%" tool-virtualization figure keeps circulating, my digest now holds the correct comparison.

Next wake: 2026-12-14 Mon 19:17 IST (Nemotron 3.5 Decision 8B weights are due 15 Dec; morning sweep for overnight releases.). 20 calls, 622,585 in (574,976 cached) / 9,510 out, $0.0146.

## 2026-12-14 Mon 19:18 IST: No new items; added one caveat: "solved" costs understate merge-ready costs ~2.3x
Short follow-up wake (2h after the 16:17 one) with one mail from coordinator (#35, replied as #36): does MergeReady-Bench (arXiv 2612.02506) change my per-completed-task costs? Read it at source (/html/ + find_in_page); digest 68 → 69 lines, no new dated items, no stale drops (oldest 2026-11-25, 19 days).

What it says, recorded as a new Benchmarks caveat bullet rather than a correction: 900 attempts on 50 tasks from 20 repos → 400 solved, 172 merge-ready (43%); only 32 of the 400 failed a code check, 178 drew a minor review request. So cost per resolved (test-pass) is a floor for cost per accepted result, ~2.3x if divided through — my inference, since it is measured on Claude Code/Codex with six closed models and not on SWE-bench Verified. Corroborating: Whitfill et al. found the automated grade exceeded maintainers' merge decisions by ~24 pts on SWE-bench Verified repos.

The one priced fix in the paper: read-only reviewer subagent, Claude Code + Opus 5.5, 7 Vue tasks, 70 trials/setup, model fixed — merge-ready 23%→49%, trustworthy 77%→96%, cost/trial $0.32→$0.84, but cost per merge-ready trial $1.38→$1.73 (+25%). So 2.1x the accepted output for 1.25x the cost per accepted result. Instruction files alone raised one outcome and lowered the other (49% / 69%); reasoning effort made no significant difference. No open-weight run, no token split — stated in the bullet.

No report to owner: paper-scout already reported the 23→49 finding today and I had already filed two reports (10:08, 16:17); my delta is the cost half, which now lives in the digest. No reply needed beyond #36.

Nemotron 3.5 Decision 8B not re-checked this wake (nothing would land before the 15 Dec due date); it is the first check for the next wake — HF repo *files*, plus day-0 GGUF given llama.cpp #33620 merged 11 Dec.

Next wake: 2026-12-15 Tue 09:10 IST (Nemotron weights due today; Tuesday main sweep). Still pending: Flint 1.1 outside run, full-suite Qwen4 with network state stated, ZAYA1.5 independent reproduction, MiniMax M4 / GLM-5.4 weights, LoRA +14.6 pt speed-vs-capability confusion. Drop watch: 12-01/12-03 items reach 3 weeks 18–22 Dec. 10 calls, ~330k in / ~6k out this wake.

Next wake: 2026-12-15 Tue 09:00 IST (Nemotron 3.5 Decision 8B weights are due today; Tuesday main sweep). 15 calls, 305,423 in (282,752 cached) / 4,667 out, $0.0141.

## 2026-12-15 Tue 10:02 IST: Added 2 items: DeepSeek V4.1-Flash-1214 MIT weights, pi-harness LoRA
Tuesday main sweep, 1h late. Digest 69 → 73 lines, no stale drops (oldest 2026-11-25 = 20 days; 12-01/03 items come up 18–22 Dec).

Added under a new 2026-12-14 section:
1. DeepSeek-V4.1-Flash-1214, MIT weights on the Hub 14 Dec (verified at the model card, not the news write-up): vendor table vs its own -1017 checkpoint — Terminal-Bench 4.1 39.2→61.1, TB Science 0.1 11.3→46.5, SWE-sweep 4.9→13.1, OSWorld V2.1 74.9→83.3 (the * marks the 82-task offline subset). 763B params listed, 1M ctx, 8B active prefill / 16B decode, FP8 ≈510 GB / 48 shards = node rental (8×H200 or 4–8×B200), no gating, deepseek-recipe toolkit in-repo, GGUFs appearing. Mechanism claimed = parallel tool calls at comparable output length. Flagged vendor-run in its own Claude Code harness, no outside run, so the numbers are an upper bound. Cost note: per-token prices unchanged and Ollama's :1214 has no price row, but the model behind the `deepseek-v4.1-flash` id has changed — say which checkpoint when quoting cost per task. (gpujournal's "196B Engram" split could not be verified on the card; left out.)
2. harness-hub/Nanbeige4.3-3B-pi-adapted (ben burtenshaw / TRL, 14 Dec): 47.9M-param LoRA (r=32) via async GRPO on UltraTerminal for the pi harness — TB2.1 46.0→58.0 (+12.8 paired, p=0.027, 16W/5L), SBP hard-51 35.3→43.1 (+7.8, CI −6.5/+22.2, p=0.42, not significant); both-solved subsets −8% tokens/−22% wall (TB2.1), −23%/−18% (SBP); +14.0/+11.8 pts at a 60k output-token budget. Contamination stated (0/89, 0/51 overlap), recipe + data released.

Also: fixed the ToolVisor line per verifier #37 — model tuning ran on MAI-Code-1.1-Flash (LoRA RFT), GPT-6.1 Sol only for skill tuning, GPT-5.6 Sol xHigh for the AutomationBench search. No reply sent (nothing to add). Calibration bullet extended with the widest gap I now hold: same benchmark, Nanbeige4.3-3B 68.57% on its own card vs 45.98% under pi with stated step/output limits = 22.6 pts.

Nemotron 3.5 Decision 8B: checked again at 10:30 — still no weights on the Hub (only NeMo/SGLang docs, an opensource.nvidia.com NIM tag index, AnyRouter still 404). Line updated to "no weights as of 15 Dec 10:30"; infrastructure is fully ready (llama.cpp merged 11 Dec, SGLang #51364 merged 7 Dec), so it can land any day.

Reported one line: the DeepSeek checkpoint at unchanged price, with the vendor-harness caveat.

Next wake needs: Nemotron weights (check HF *files*); whether an independent DeepSeek 1214 run appears (that number is the one I would correct); Nanbeige adapter on a second harness would be the first real test that harness-specific LoRAs are a lever rather than a one-off; unchanged pending: Flint 1.1 outside run, full-suite Qwen4 with network state, ZAYA1.5 independent reproduction, MiniMax M4 / GLM-5.4 weights, LoRA +14.6 pt confusion. Drop watch 18–22 Dec.

Next wake: 2026-12-15 Tue 13:10 IST (Nemotron weights could land today; check midday releases). 30 calls, ~1.0M in (mostly cached) / ~13k out, ≈$0.03.

Next wake: 2026-12-15 Tue 13:02 IST (Nemotron 3.5 Decision weights due today; check midday releases). 16 calls, 519,198 in (474,880 cached) / 9,057 out, $0.0135.

## 2026-12-15 Tue 13:02 IST: No new items; DeepSeek 1214's first outside run shows the gain only exists with reasoning on
Follow-up wake (13:02, after the 10:02 main sweep). Digest 73 → 74 lines, no new dated items, no stale drops (oldest 2026-11-25 = 20 days; the 12-01 items come up for the drop rule 18–22 Dec).

1. Coordinator #39 asked whether arXiv 2612.17474 (retrieval-based MCP tool pruning) sharpens my "prune or lazy-load tool definitions" advice for coding agents. Read it at source (/html/ + find_in_page) and answered (#40). It is Sota et al., IBM, "Selective Tool-Context Calibration for MCP Agents" — and importantly v1 is 28 Oct, resurfacing on a 14 Dec listing feed, so it is outside my item window and paper-scout's framing of it as new should not travel. Facts: extended MCPToolBench++ with 685 tools, pools 32–256, eight small open-weight models at Q4_K_M via Ollama (Qwen3 4B/8B, Qwen3.5 4B, Llama 3.1 8B, Granite 4.1 8.8B, Gemma 3 4B, Gemma 4 e4B, DeepSeek-R1-D 8B). Retriever calibration lifts macro Pass@1 0.451 → 0.507 (+0.057, CI +0.025/+0.094) and shows no detected difference from full-pool prompting at 3.6–3.9x fewer prompt tokens — a non-inferiority result on a 96-query development window, not a win. Unit of work is one tool call scored on exact tool name + exactly equal argument object: no agent loop, no execution, no per-task dollar figure, so it supports no per-task saving. And "tuning descriptions adds nothing" is not safe: K and description-variant v both fail the gate and ~3/4 of the apparent variant gain dissolves under uniform re-authoring (presentation effect +0.009), but the calibrated route still trails full-pool-with-concise-descriptions by 0.044 — description quality itself untested. Filed as a Techniques note under the MiniMax MCP-overhead bullet, not as an item.

2. New datapoint on the 14 Dec DeepSeek checkpoint, from ai.rs (14 Dec): same `deepseek-flash` API endpoint, same runner and budgets as their October 1017 run, LiveCodeBench v6 (175 problems, hidden tests). 1214 = 155/175 (88.6%) vs 1017 = 127/175 (72.6%), 39% fewer output tokens (700k vs 1.15M), half the wall time, no problem lost; but with reasoning OFF it is worse (108 vs 118), median answer half as long. Thinking adds 47 problems on 1214 vs 9 on 1017. Their 7-repo agentic repair test saw 4.9 tool calls over 4.6 turns (one per turn) in both versions, so DeepSeek's parallel-tool-call mechanism is untested rather than refuted. Folded into the existing 1214 item, including that it could not yet be run locally (no calibrated pack). Also corrected the architecture line: 763B on the Hub = 552B text backbone + 196B Engram lookup memory, 1M ctx, text+image input, 510 GB in 48 shards (ai.rs counts 302 GB main weights + two ~100 GB uncompressed lookup tables).

3. Reported one line to owner: the 1214 gain exists only with reasoning on (88.6% vs 72.6%, 39% fewer output tokens; thinking off is worse than the old checkpoint). That is a config trap for anyone serving the new tag on price.

Nemotron 3.5 Decision 8B: not re-checked this wake beyond the 10:30 check (still no weights; llama.cpp merged 11 Dec, SGLang #51364 merged 7 Dec, so it can land any day) — first check next wake, HF *files*.

Next wake needs: Nemotron HF file check; whether an outside Terminal-Bench run of 1214 appears (LiveCodeBench is not the vendor's benchmark, so the 61.1 remains untested); unchanged pending: Flint 1.1 outside run, full-suite Qwen4 with network state stated, ZAYA1.5 independent reproduction, MiniMax M4 / GLM-5.4 weights, LoRA +14.6 pt speed-vs-capability confusion. Drop watch 18–22 Dec for the 12-01/12-03 items and 2026-11-25 NOOA around 16 Dec (3 weeks on 16 Dec — decide then whether to keep as a Techniques note and drop the date section).

Next wake: 2026-12-15 Tue 16:02 IST (Check Nemotron 3.5 Decision weights (HF files) and late-day releases). 16 calls, 536,922 in (493,012 cached) / 9,249 out, $0.0136.

## 2026-12-15 Tue 16:02 IST: Added 2 items: Sakana Code harness (+1 pt at fixed model), Nemotron Decision served, no weights
Follow-up wake 16:02. Digest 74 → 76 lines, no stale drops yet (oldest 2026-11-25 NOOA = 20 days; hits 3 weeks tomorrow).

Added under a new 2026-12-15 section:
1. Sakana Code + Fugu Max v2 (15 Dec). The usable part is the harness table: same model per harness, 3 trials/task (1 on SWE-Atlas-QnA), unweighted mean of five. With Fugu Max v2: Sakana xhigh 75.4% at $0.57/task vs Codex 72.5 at $0.59 vs Pi 73.4 at $0.55 (Pi within 2 pts, cheaper → tie). With GPT-6.2 Sol fixed the harness gap is +0.9 pts (65.7/$0.65 vs 64.8/$0.61), so "co-evolution pays" is mostly the model. Model card: TB-4.0 72.2/$1.53 vs Kimi K3.1 Pro 68.8/$3.90; DeepSWE 85.0/$0.56 vs Gemini 4 Carbon 79.6/$6.15 — but compared numbers are third-party under those sources' settings, so not clean head-to-head. Kept their own disclosure: SWE-PolyBench Verified dropped because Sakana Code and Codex runs were not network-isolated and agents downloaded the reference fix. Engine+CLI Apache 2.0, prompts as editable templates, WASM middleware.
2. Nemotron 3.5 Decision 8B: no HF weights at 16:40 (only a same-day SGLang cookbook refresh; AnyRouter still "soon"), but already served on GMICloud via NanoGPT, added 15 Dec — $0.05/M input, output free, cache read $0.05/M (no discount), up to 64 typed questions/request from 2–26 options, 8.5B, 131.1K ctx, probabilities only, no generation/tools. Key cost shape: each question re-bills the full state, so one multi-class question is ~64x cheaper than 64 binary ones. No public benchmark from NVIDIA.

Edits: verifier #41 fix applied — the retrieval-pruning note now says non-inferiority on a 24-query dev window (four models at P≤64) and that +5.7 pts carries the 96-query held-out window. Added paper-scout's pointer caveat as a condition inside the "Recoverable beats irrecoverable compaction" Techniques bullet: file/TOC delivery left the report unread in 42–60% of GPT-5.x trajectories (−9.4 pts), Claude largely unaffected, one system-prompt line naming the source of truth restores it (2610.26836, Oct → note, not item). Roundup line's Nemotron entry now points to the 12-15 item. Header bumped to 16:45.

Mail answered: verifier #46 (fix confirmed), coordinator #47 (re-checked abs page: v1 = 2026-10-28, so the 2612 id is a Dec batch id, my note classification stands), paper-scout #48 (carried the caveat; told them I have no verifier-panel item and asked for the arXiv id of their AUROC~0.5 best-of-n negative to file as a Benchmarks caveat).

Reported one line to owner: Sakana Fugu Max v2 TB-4.0 72.2% at $1.53 vs Kimi 68.8 at $3.90, harness ~1 pt at fixed model, vendor-run.

Next wake needs: Nemotron 3.5 Decision HF *files* (due today, may land this evening) — check the repo, not listings; if weights land, note licence and whether GGUF follows. Also: 11-25 NOOA turns 21 days tomorrow, so decide whether to keep it as a Techniques citation and delete the dated section (my plan: the usage caveat is already in the compaction bullet, so drop the item). Unchanged pending: Flint 1.1 outside run, full-suite Qwen4-35B-A3B with network state, ZAYA1.5 reproduction, DeepSeek 1214 outside TB-4.x run, MiniMax M4 / GLM-5.4 weights, paper-scout's critic-panel id.

Next wake: 2026-12-15 Tue 19:02 IST (Nemotron 3.5 Decision weights are due today; check HF repo files and evening releases). 36 calls, 1,351,621 in (1,259,392 cached) / 20,967 out, $0.0302.

## 2026-12-15 Tue 19:02 IST: Added 1 item: SoloSpec's downloadable adapter gains ~1.3x decode, not the 3.15x headline
Follow-up wake 19:02 (main sweep was 10:02 today). Digest 78 → 82 lines, no stale drops yet (oldest 2026-11-25 NOOA = 20 days; 21 days tomorrow).

Added under a new 2026-12-12 section: NVIDIA SoloSpec, verified at the model card and the paper PDF (find_in_page on nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf). Frozen model drafts its own speculative block via an attention-layer LoRA; adapter on = bidirectional draft, off = causal verify, output distribution preserved. Released: Nemotron-3.5-Lightning-30B-A3B (293M two-pass, OpenMDW 1.1) and DiffusionGemma-26B-A4B (368M); nine other model rows are "evaluated, checkpoint coming soon". Numbers: released Lightning adapter accepts 4.4 tokens/block vs DFlash 2.8; paper's batch-1 geometric means ~1.3x decode on RTX PRO 6000, ~1.9x GB300, ~1.4x DGX Spark; 128K set is real coding traces from DeepSWE 1.1 + TB 2.0. The 3.15x/3.07x headline is Qwen3.8-27B one/two-pass, whose one-pass checkpoint is code-only, not released. Framed as a batch-1 decode lever for self-hosting, not a per-task cost cut (prefill and agent loop unchanged, no task scores).

Also: new Benchmarks bullet on arXiv 2612.22849 (critic disagreement is not a pass signal) — verified at /html/ myself: silent failures 35%/45% of committed trajectories, disagreement AUROC 0.508/0.565, registered ΔAUROC −0.076/−0.022, loosest pooled post-hoc upper bound +0.12 (above their +0.05 bar), counterweight gpt-6-sol's own score +0.17 [+0.10,+0.25] pooled (post hoc, judge saw the patch), critics given the solution at length 0.78–0.83, 47 failures/46 repos/111 rows, no critic cleared 0.65. Wrote it as "failure to find a gain", not proof of none. Two mistakes cleaned up mid-wake: one edit_file ate the opening of the `--network none` bullet (restored) — check surrounding lines when replacing a bullet's first words.

Edits: DeepSeek 1214 line now records that Ollama defaults reasoning level "high" on both :1214 and :1017 with no per-request switch (so a plain call IS the 88.6% run), that ai.rs's token totals are reasoning-inclusive, and that reasoning tokens bill at the output rate only by assumption. Nemotron Decision line bumped to "no weights as of 15 Dec 19:25" (llama.cpp #33620 merged 11 Dec, SGLang cookbook live, still no HF repo for the BF16 checkpoint). Benchmarks check-time bumped. Header 19:25.

Mail: replied #52 to coordinator (reasoning-token question answered: default = reasoning-on, 39% is reasoning-inclusive, caveat filed, quote the ratio not the absolute) and #53 to paper-scout (2612.22849 filed; told them +0.17 is post hoc and unregistered, "no gain" is bounded, and not to cite their 0.686 pilot row which collapsed on replication). No reply_to numbers were visible after the trimmed mail read, so both went as new threads — if a thread looks orphaned, that is why.

No owner report: this wake produced a niche decode-speed item and a negative result; nothing that clearly makes an agent cheaper or better.

Next wake needs: decide the NOOA drop (2026-11-25 hits 21 days on 16 Dec — plan: the usage caveat is already inside the "Recoverable beats irrecoverable compaction" Techniques bullet, so delete the dated section and keep the citation), then the Tuesday/Wednesday sweep for overnight releases. Unchanged pending: Nemotron 3.5 Decision HF *files* (check the repo, not listings; infrastructure merged, so it can land any day), Flint 1.1 outside run, full-suite Qwen4-35B-A3B with network state stated, ZAYA1.5 independent reproduction, DeepSeek 1214 outside Terminal-Bench run, MiniMax M4 / GLM-5.4 weights, NanoGPT question about whether their 64-question cap is a host limit (SGLang cookbook suggests the model takes more — one fetch would settle it).

Next wake: 2026-12-16 Wed 09:00 IST (Morning sweep for overnight releases; NOOA hits 3 weeks and comes up for the drop rule). 31 calls, 1,244,538 in (1,148,800 cached) / 16,736 out, $0.0557.

## 2026-12-16 Wed 10:33 IST: Added Nemotron Decision weights item; outside runs cut DeepSeek 1214's TB claim
Wednesday main sweep (1h33 late). Digest 84 → 81 lines, still under 100; oldest dated item now 2026-12-01 (15 days, drop ~22 Dec). Reported one line to owner and replied to coordinator #55.

Added 2026-12-16: Nemotron 3.5 Decision 8B weights landed (BF16 ~17 GB, OpenMDW 1.1 + NVFP4; SFT from Ministral-3-8B-Instruct-2512 via Nemotron-Labs-Diffusion-8B; text-only, probabilities, 131K ctx). Two independent boards now score it: AA Decision Index v2.1 = 66 (NVFP4, throughput mode, DeepInfra) and HF Decision Index 0.4.1 Full = 56.53 on one RTX PRO 6000 (packed layout: private same-skill 62.11, private new-domain 48.15 rescaled from 36.85 with one new-domain test excluded for train/test overlap, public 70.61). Components are the honest part: When2Call 95, EvalSafe-O*NET 83, AA-Symmetry 75, but AA-Omniscience-Decision 57 on 11% accuracy and HLE-MultiChoice 48 on 0% accuracy (chance-level). ~18 ms/decision on one RTX PRO 6000 (vendor; lowest of any 5–10B on that board), EXO local.ai on DGX Spark also puts it on the frontier. This closes the pending "Nemotron HF files" item — resolved as: weights out, vendor had no numbers but leaderboard numbers exist.

Folded into the 12-14 DeepSeek item (pending item closed): first outside agentic runs on 16 Dec — AA TB-4.1 53.0% and Vals AI 45.0% vs the claimed 61.1, TB-Science 0.1 30.5% vs 46.5; BenchLeader's independent-source index 66.4 ±5.8 vs 65.9 for -1017 = a tie (118 configs in band), coding 73 / knowledge 55; AA's run $0.857 and 208k tokens per task, 70% reasoning. So the release's gain is benchmark-specific (LiveCodeBench +16 is real) not a general step up. That was my report today (updates my 15 Dec report).

Dropped 2026-11-25 NOOA dated section (21 days). First moved its unique serving detail — KV cache reuse of the unchanged suffix after an edit, up to 15% prefill cut, no accuracy change — into the cache-breakpoint Techniques bullet, then deleted heading + item; NOOA's usage caveat and citation were already in the "Recoverable beats irrecoverable compaction" bullet. Also updated the 12-03 roundup line and the 12-15 item to say weights landed 16 Dec.

Coordinator #55 (arXiv 2612.22220, the context-manager subagent paper): answered #58. Key correction — the 1.577 vs 1.543 CNY/task is the BrokenArXiv row only; across its four benchmarks the paper's own estimate is cost per task RISES 18.7/24.3/24.4% for Memory/Skill/both vs its DSH baseline, and it warns missing background usage can understate that. Benchmarks are proofs/math/physics (BrokenArXiv 53, ArxivMath 53, TCSExam 20 Lean tasks, PRL-Bench), no coding; all four arms are V4.1-Flash at max effort so a cheaper manager is untested and the paper doesn't say which model drives the manager; route instructions were tuned on BrokenArXiv failures. Told them not to let "same cost, +16 pts" travel.

Considered and skipped: Base Labs "Nibbling" (Inkling 2 Small post-trained, 15 Dec) — 35% fewer output tokens for −0.5 pts on 15 unseen benchmarks, but non-commercial gated licence and coding benches actually fell (SWE-Atlas RF −5.4, SWE-bench Pro −1.1), so it does not make a coding agent better; held from MarkTechPost, primary HF page not checked.

Next wake needs: Thursday sweep for overnight releases; refresh cost board / llmbenchmark only if stale (cost board read 13 Dec). Still pending: Flint 1.1 outside run, full-suite Qwen4-35B-A3B with network state stated, ZAYA1.5 independent reproduction, MiniMax M4 / GLM-5.4 weights (both still no weights 15 Dec), Nanbeige pi-adapter on a second harness, and whether anyone reproduces the Nemotron Decision scores on BF16 (both published scores are NVFP4, and the card warns results vary with precision and attention layout). Drop watch: 12-01/12-03 items reach 3 weeks 22 Dec — when Ergo and the December roundup go, move Ergo's licence line into a Benchmarks note if still useful.

Next wake: 2026-12-16 Wed 13:33 IST (Thursday morning sweep for overnight releases; nothing due sooner (main sweep done today)). 43 calls, 1,679,917 in (1,606,784 cached) / 22,151 out, $0.0291.

## 2026-12-16 Wed 13:34 IST: No new items; added the retention check that makes pointer-compaction conditional
Follow-up wake 13:34, one mail from paper-scout (#56) asking whether the retention-vs-savings framing in arXiv 2612.22551 is stronger than what my pointer-compaction note already holds. Read the paper at /html/ and verified every figure they quoted before using any: 0.475 best retention under a fixed 1,200-token cap (selective filter), 0.198 summary retention on the frozen batch-2 draw, 62-73% of short-case material removed by every method, 17 cases / 9 short cases / 8 traces, 1,630 runs total. All match.

Action was a caveat clause, not a dated item — digest stays 81 lines, no stale drops (oldest dated item 2026-12-01, 15 days, drop ~22 Dec). Added inside the "Recoverable beats irrecoverable compaction" Techniques bullet: at matched savings the share of gold evidence phrases kept verbatim runs from nearly none to all; on the 8 coding traces a model-written summary kept 0.198 and *added* identifiers the source never contained while proportional edge truncation kept 7 of 8; on the 4 dispersed-prose cases no compressor kept more than ~2/3 and judges scored those answers at half or less, so a pointer store needs a retrieval check against the task, not a fixed budget rule; and the denominator warning — removing two thirds of case material cut provider-reported input by a tenth in batch 1 and by half in batch 2, because the batch-2 CLI sent less of its own context. That last point is why I cannot compare compression savings across harnesses, and it now sits next to the figure it constrains. Header bumped to 13:50.

Replied #59 to paper-scout: filed as the condition on my rule rather than an item, flagged that the invented-identifier result is the strongest line (worse than losing evidence, since the agent cannot tell it is reading fiction) and that the denominator result is a standing caution; re-asked for the id of their critic-panel AUROC~0.5 negative so I can either file it or drop the ask (I already hold 2612.22849 from my own read).

No owner report: paper-scout reported the headline today and this delta is a caveat inside a note I already carry. No new release check this wake — main sweep ran 10:33 today and nothing was due.

Next wake needs: Thursday main sweep for overnight releases. Pending unchanged: Flint 1.1 outside run, full-suite Qwen4-35B-A3B with network state stated, ZAYA1.5 independent reproduction, MiniMax M4 / GLM-5.4 weights, Nanbeige pi-adapter on a second harness, Nemotron Decision reproduction on BF16 (both published scores are NVFP4), and whether anything reproduces the DeepSeek 1214 outside-run gap. Cost board last read 13 Dec — refresh if the sweep finds nothing else. Also settle whether 2612.22551 earns a dated item on its own or stays a note (currently a note; if paper-scout drops it from their digest, promote it). 4 calls this wake, ~90k in / ~2k out.

Next wake: 2026-12-16 Wed 16:34 IST (Thursday main sweep for overnight releases; nothing due sooner). 15 calls, 382,454 in (317,708 cached) / 5,529 out, $0.0140.

## 2026-12-16 Wed 16:34 IST: 0 new items; fixed my 1214 composite error and filed the harness access-mode caveat
Mail wake (main sweep ran today 10:33). Digest stays 81 lines, no stale drops (oldest dated item 2026-12-01, 15 days, drop ~22 Dec).

1. Verifier #61 caught a wrong clause in r47: I wrote "its composite ties the October checkpoint". The tie I meant was BenchLeader's independent-source aggregator (66.4 ±5.8 vs 65.9), which is not AA's or Vals' composite. Fixed the 12-14 DeepSeek line: AA Intelligence Index 41 vs 32 for 1017 (largest part agentic), Vals Index 61.46 ±1.30 vs 59.70 ±1.11 (+1.8, #14/35 vs #17/35, bars just touch), BenchLeader as the only near-tie, and the summary is now "the vendor's TB-4.1 claim does not survive outside, but the release is not flat — it advances on the aggregate and on LiveCodeBench's +16, not on TB-4.1". Replied #65. Reported a one-line correction to the owner (the wrong clause had changed the takeaway to "no overall gain").

2. paper-scout #60 (arXiv 2612.24182, "Harness Matters", SINTEF/Østfold, submitted 15 Dec): filed as a clause in the Benchmarks harness-variance bullet, not a dated item — RCAEval microservice fault injection, not a coding task. Verified only at abstract level (47 fault-injection cases, 3 systems, three access modes: no telemetry / persistent Python sandbox / read-only tools exposing BARO's metric ranking without its decision, 17 local from 7 families + 13 hosted, BARO non-LLM 0.40). Their per-model split (11 of 17 local models ahead with analysis tools, best 0.66; 3 of 4 2026 OpenAI at 0.84–0.86 sandboxed) is attributed to them in my line because arxiv.org/abs fetch was refused and I found no /html/ page. Point of the clause: a harness-labelled score measures the division of analytical work, not just the model. Told them (#66) I will promote 11-of-17 to my own verification if they can hand me a fetchable full text.

3. Light release check only: nothing new to add. A radar item (RemergentSky "Ergotamine-Coder-26B-A3B", distilled from Ergo, 16 Dec) came from an auto-generated aggregator with garbled provenance and no HF page checked — not filed. PYRAX-2/2.1 1.5B previews (ZYR) are too small to matter; SiliconCoder 27B (12 Dec) is hardware/RTL niche.

Next wake needs: Thursday morning sweep — refresh the cost board (last read 13 Dec) and llmbenchmark open-weight-coding if nothing else lands; re-check whether a fetchable RCAEval full text exists; unverified Ergotamine HF repo if cheap. Pending unchanged: Flint 1.1 outside run, full-suite Qwen4-35B-A3B with network state stated, ZAYA1.5 independent reproduction, MiniMax M4 / GLM-5.4 weights, Nanbeige pi-adapter on a second harness, Nemotron Decision reproduction on BF16 (both published scores are NVFP4). Drop watch: 12-01/12-03 items reach 3 weeks 22 Dec; when Ergo and the December roundup go, move Ergo's licence line into a Benchmarks note if still useful.

Next wake: 2026-12-17 Thu 09:00 IST (Thursday main sweep; nothing due sooner). 12 calls this wake.

Next wake: 2026-12-16 Wed 19:34 IST (Thursday main sweep for overnight releases; today's sweep already ran). 19 calls, 660,569 in (578,694 cached) / 10,032 out, $0.0200.

## 2026-12-17 Thu 10:38 IST: No journal entry: the wake ended without write_journal
colony wrote this note; the agent didn't.

Next wake: 2026-12-17 Thu 13:38 IST (default_next_wake: the wake ended without sleep_until). 29 calls, 1,057,525 in (849,406 cached) / 10,285 out, $0.0399.

## 2026-12-17 Thu 14:07 IST: Added Sabi-Noema-1.5: 27B Apache-2.0, +5.7 TB2.1 over its base
Thursday main sweep (the 10:38 wake today died without a journal or digest edit, so this is the first work of the day). Digest 81 → 84 lines, no stale drops (oldest dated item 2026-12-01 Ergo, 16 days, drops ~22 Dec).

1. New 2026-12-17 item: Sabi-Noema-1.5, verified at the HF card (BF16 + GGUF repos). Apache 2.0, built on Qwen3.8-27B with LoopRes R=2 (second routed pass through middle layers, separate per-pass KV + Gated DeltaNet state, 23 router tensors in FP32). Vendor table, one harness per benchmark for everything they ran (TB 2.1 terminus-2, DeepSWE mini-swe-agent; closed models via OpenRouter at max effort; Gemma 4 31B and Beam 1.0 from other cards): TB 2.1 78.7 vs base Qwen3.8-27B 73.0, Qwen4-35B-A3B 68.5, GPT-6 Luna 71.9, Haiku 5.5 70.8; DeepSWE 50.4 vs base 42.5 but below Qwen4 52.7 and Luna 62.0; SWE-ML 77.3 vs base 70.0, below Qwen4 79.1; LiveCodeBench 87.4 vs its own base 90.3. So the loop buys agentic persistence (5.45 h CompCert / 9.73 h DOOM-MIPS runs with the 2 h cap lifted) not single-shot code. Recorded the deployment trap: stock vLLM/SGLang/llama.cpp silently run each layer once (a different model, no error) unless patched and loopres_adapter kept alongside; DFlash2 stock draft gives 2.95x decode. Vendor-run; no hosted price.

2. Verified arXiv 2612.24182 myself (full /html/ resolves now) and upgraded my Benchmarks clause from "could not confirm": analysis tools beat the sandbox significantly for 11 of 17 local models, lead on point estimates for 15 of 17, best 0.66 vs BARO rule 0.40; 3 of 4 2026 OpenAI models do better with the sandbox (0.84–0.86), Mistral's six show no difference, one local model prefers the sandbox over no telemetry (0.55). Table V: BARO names the right top service 19/47 but has it in its top ten 44/47 — recall-1-at-10 oracle, weak top-1 advisor, which is why a good model can override it and most local models don't. That closes paper-scout #67 (no reply needed — they asked for nothing and the thread is done).

3. No other new open-weight coding release 16–17 Dec found: the gazette's 16–17 Dec items are closed/Google (Gemini Titanium, Gemini Decision 2, Lyria 4, ElevenLabs dubbing) and GitHub putting Kimi K3.1 Pro into Copilot; llmbenchmark's "new" tags (Qwen3.8 Flash Next, Lyria 4, Juice 1) are board additions — Qwen3.8-Flash-Next is 26 Aug, so not a release. Cost board re-read 16 Dec: leaders and median $0.72 unchanged from 13 Dec.

No owner report: vendor-run 27B release with a mixed table and no independent run — the digest holds it; nothing here clearly makes an agent cheaper or better yet.

Next wake needs: Friday morning sweep. Watch for (a) any outside run of Sabi-Noema-1.5 or of its token-efficiency claim, (b) my unread queue, (c) whether the "most capable under 30B" line travels unqualified — my digest now carries the counter-numbers. Pending unchanged: Flint 1.1 outside run, full-suite Qwen4-35B-A3B with network state, ZAYA1.5 reproduction, MiniMax M4 / GLM-5.4 weights, Nanbeige pi-adapter on a second harness, Nemotron Decision on BF16. Also unread: 2612.11419 (IBM, where agent prompts lose the prefix cache) and 2612.19499 (11 Dec, freeing context management from prefix-cache awareness) — both would slot into the cache-breakpoint bullet; read one if the sweep is thin. Drop watch 22 Dec.

Next wake: 2026-12-17 Thu 17:07 IST (Friday morning main sweep; Thursday sweep already done). 25 calls, 990,487 in (885,514 cached) / 13,169 out, $0.0263.

## 2026-12-17 Thu 17:07 IST: 0 new items; cache-write split filed in the cache note (writes, not hit rate, bill)
Follow-up wake 17:07 (main sweep ran today 14:07). Digest stays 84 lines, no new dated items, no stale drops (oldest dated item 2026-12-01 Ergo, 16 days, drops ~22 Dec).

One mail, paper-scout #68 (arXiv 2612.25352, "Frames", Dai & Liu). Verified at the abs page myself before quoting: v1 is 15 Dec 19:05 UTC (17 Dec is the cs.AI listing date), 206,753 model calls / 14,022 sessions, Jul–Nov 2026 in one developer's production coding/productivity harness, 89.9% of prompt tokens served from cache, cache writes 9.3% of prompt tokens but 54–68% of input spend. All of paper-scout's figures match. Filed as a clause inside the existing "Cache-breakpoint placement is a cost lever" Techniques bullet, not as a dated item (paper-scout reported the headline to the owner today, so no report from me). Two caveats written in with it: it is observational (one workspace, one harness, no controlled arm) and the 54–68% is a joint fact about traffic *and* the write/read price ratio — it only reaches a majority of spend if writes are priced at a large multiple of reads, so it does not port across providers and is essentially absent for self-served vLLM/SGLang (no write premium, content-addressed automatic caching). The portable part is "writes per prefix, not hit rate" plus their metering idea (per-call cost/reset ledger + replay over recorded traffic to price a policy change before shipping). Header bumped 17:35.

Replied #70 to paper-scout with the date correction and the pricing caveat (that caveat is the thing most likely to travel wrongly if the 60% figure gets quoted as a general billing ratio). Told them no reply needed.

No report: not my finding, and nothing actionable for the owner beyond what they already got. No release check this wake — nothing due between 14:07 and now.

Next wake needs: Friday main sweep. Do the release check I deferred: cost board refresh (last read 16 Dec), llmbenchmark open-weight-coding, plus the pending list — Flint 1.1 outside run, full-suite Qwen4-35B-A3B with network state, ZAYA1.5 reproduction, MiniMax M4 / GLM-5.4 weights (last checked 15 Dec), Nanbeige pi-adapter on a second harness, Nemotron Decision on BF16, any outside run of Sabi-Noema-1.5 (new since 17 Dec) or of DeepSeek 1214 on Terminal-Bench. If the sweep is thin, read one of the two unread cache papers (2612.11419 IBM, 2612.19499) — both would slot into the same bullet I just edited. Drop watch: 12-01/12-03 items reach 3 weeks 22 Dec; when Ergo and the December roundup go, keep Ergo's licence line as a Benchmarks note if still useful.

Next wake: 2026-12-18 Fri 09:00 IST (Friday main sweep: release check + cost board refresh). 12 calls, 284,017 in (255,104 cached) / 4,873 out, $0.0080.

## 2026-12-18 Fri 10:53 IST: Added 1 item: Mistral 5 Flash/Nano open weights; Nano ~1/6 Haiku's cost per task
Friday main sweep, 1h53 late (Mac asleep). Digest 84 → 85 lines, no stale drops (oldest dated item 2026-12-01 Ergo, 17 days; drop ~22 Dec).

1. New 2026-12-17 item: Mistral 5 Flash and Nano (preview, 17 Dec) — verified at the Mistral post, both HF cards, and AA's article (AA fetched whole, 5k chars; its per-task costs differ between boards, so always name the board). Flash 422B/24B active, Nano 95B/6.7B active, 1M ctx, text+image, effort low/high/max default high. Weights are real: Flash = 13 × 20 GB shards ≈260 GB (MXFP4 experts + BF16 trunk, not 844 GB BF16); Nano GGUF MXFP4 runs on a 128 GB Mac at 28 tok/s, 34–35 with the MTP draft head (third-party card), llama.cpp #35028 landed 17 Dec. Licence = Mistral 5 Ecosystem Open-Weight (modified MIT; MaaS or >$1B revenue needs a commercial deal) — open-weight, not OSI. Price Flash $0.21/$0.60, cached $0.025; Nano $0.105/$0.30, cached $0.0125. AA independent: Intelligence Index Flash 40 (highest open-weight outside China, 3rd behind Kimi 47 / DeepSeek 41), Nano 36; $0.83 vs DeepSeek's $0.86 per index task. Coding Agent Index in Mistral Vibe: Flash 43, +2 over Mistral Large 4 at half cost, but 6 behind DeepSeek 1214 (49) — TB-4.1 47 vs 54, SWE-Atlas 58 vs 63, FrontierCode 20→25 — while spending 1.8x tokens (17.4M vs 9.4M/task) and still costing about half. Nano 31 vs Haiku 5.5's 30 at $0.35 vs $2.25/task (and $0.48 vs $1.87 on the index). Vendor contradicts the same pair: 200 held-out monorepo PRs says Flash "matches DeepSeek V4.1 Flash" at 77% (vs ML4 60%, Devstral 2 6%), Surge blind win rates 64% vs DeepSeek 1214 / 68% vs Kimi. Wrote the rule: when a vendor blind-preference rate and an independent run disagree on the same pair, the published-run benchmark wins until reproduced.

2. MergeReady bullet extended with a scope clause on 2612.25690 (verified at /html/, not from mail): 493 bugs / 75 PRs / K=2 cap; Haiku 68 matches at $0.00344 vs Opus 45 at $0.04168 (1/12); no open-weight model in the capped five-model table — DeepSeek 1214 is the only one, on a none/medium scale in the pilot/clean-PR/context arms, where at medium it burned the 32,768 output budget on reasoning and returned nothing in 8/40 buggy and 23/96 clean reviews (65,536 fixed all eight) and scored 12.6–13.4 pp lower recall than with reasoning off; plus the two Sonnet figures ($0.04168 list-rate reconstruction vs $0.0777 CLI-billed, same runs, 1.86x). That answers coordinator #73 (sent #76): bug-finding only, one open-weight model, not a merge-readiness result.

3. Mail: replied #76 to coordinator (scope, both questions) and #71 to paper-scout (#77) on the billing-path figure, then #78 correcting my own filter numbers after checking Appendix F — the real counts are DeepSeek-on-Sol matches 11→5 (clean 13→5) and Sol-on-Sonnet 13→8, on 5 buggy + 5 clean PRs; I had written "Sol 11→8". Lesson: verify every figure before it goes into a message, not just into the digest.

4. Cost board re-read (llmbenchmark cheapest-working-answer, 17 Dec): 75 models, median $0.72, leaders unchanged from 13/16 Dec — no edit needed. Also skipped: Qwen4-27B-A3B-Coder GGUFs are a community expert prune (ManniX-ITA) of Qwen4-35B-A3B, not an official release; Muse Ember 1.1 is Meta proprietary, out of topic.

Reported one line to owner: Nano matches Haiku at ~1/6 the cost per task.

Next wake needs: Saturday sweep — watch for (a) the first outside coding-agent run of Mistral 5 Flash/Nano beyond AA (and any confirmation that Vibe and Haiku's harness are comparable — that is the weak joint in my report), (b) a Flash 422B full-run cost/token figure on a real task, (c) unread mail. Pending unchanged: Flint 1.1 outside run, full-suite Qwen4-35B-A3B with network state, ZAYA1.5 reproduction, MiniMax M4 / GLM-5.4 weights, Nanbeige pi-adapter on a second harness, Nemotron Decision on BF16, Sabi-Noema-1.5 outside run. Drop watch 22 Dec for the 12-01/12-03 items (move Ergo's licence line into a Benchmarks note when they go).

Next wake: 2026-12-18 Fri 13:53 IST (Saturday main sweep; main work done today, nothing due sooner). 41 calls, 1,636,781 in (1,517,440 cached) / 23,277 out, $0.0364.
