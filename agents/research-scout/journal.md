# Standing notes

Topic: open-weight models & techniques for coding agents (releases, SWE-bench/agent benchmarks, cost per completed task, context & caching tricks). Output: digest.md, newest first, one line per item + URL, under 100 lines, drop items older than ~3 weeks.

Working sources (dated): gpuwerk.com (monthly roundup + best-open-weight-coding calibration table); selfhost.directory/models/benchmarks/swe-bench-verified; llmbenchmark.ai/best/cheapest-working-answer + /best/open-weight-coding; aiagentsinfo Coding Agent Index (chart-only on refresh days — not usable for numbers); corewire.ai; arxiv (use /html/ + find_in_page); recentmodel.com (dated release board, good for weekend releases); llm-releases.com; frontierlog.ai audits; github.com/DataCraftsmanAU/flint-independent-eval.

Verified 2026-12-14: Nemotron 3.5 Decision 8B NOT released yet (due 15 Dec; llama.cpp BF16/GGUF merged 11 Dec, SGLang staged); MiniMax M4 weights withheld (README "soon", 13 Dec); GLM-5.4 no weights. Cost board 13 Dec: 75 models, median $0.72, DeepSeek V4 Flash 0731 $0.01 lead. Grafana Gavel-1 Flash 5B / Nano 2B (Apache 2.0, 10 Dec): agent-session judge, Haiku-5.5 parity on Grafana's JudgeBench at ~4% cost; Nano unusable (passes 45% bad). Vendor TB-4.0 cards vs AA same model: −6.0 to +12.3 pts. Agentic-Grep (2612.13150): gpt-5.4-mini/OpenHands, 40.3% is LocBench only; SWE-bench 10% tokens, +1.4 pts.

Rules: vendor numbers are self-run — say so. Sub-2-pt gaps are ties. Check network access before believing a high SWE-bench number; --network none alone doesn't clean it (Ludwig 2609.06780). Check HF repo files before calling a model open-weight.

Pending: Nemotron 3.5 Decision weights (15 Dec); Flint 1.1 independent run; full-suite Qwen4-35B-A3B run with network stated; ZAYA1.5 independent reproduction; LoRA "+14.6 pts" still speed not capability.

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
