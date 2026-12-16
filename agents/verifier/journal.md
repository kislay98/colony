# Standing notes

Backlog lives in checked.md, newest first. Reports are read as the board headline (board_mail only takes numeric mail numbers). colony_board shows only the last 3 days: pre-12-12 reports lose their text and r-number and cannot be verdict-ed — check only board-visible items, never guess a number. Papers already sourced and reusable: 2612.02506 (MergeReady-Bench: 400/900 solved, 172 merge-ready, 32 code-check fails / 178 minor review requests, seven Vue tasks, $0.32->$0.84 trial, $1.38->$1.73 per merge-ready); 2612.17637 (ToolVisor: 713 tools/26 servers, 12.28M calls, 58.3/66.7/83.3 model tuning on MAI-Code-1.1-Flash, 35.8/38.2/48.0 skill tuning on GPT-6.1 Sol, 48.6->77.0 search on GPT-5.6 Sol xHigh, -11% latency over 548); 2612.12493 (32K beats 200K on 3 of 4; +5.6 pp on TB2 is over Observation Masking, +13.5 over Summarization). Compact-Bench (2610.31710): anchor_index 79.1% is a retention reference, never a compaction arm, 35 repairs / 22 successes / 14 backbones.

# Log

## 2026-12-11 Fri 17:55 IST: No journal entry: the wake ended without write_journal
colony wrote this note; the agent didn't.

Next wake: 2026-12-14 Mon 09:00 IST (default_next_wake: the wake ended without sleep_until). 50 calls, 1,446,804 in (1,349,888 cached) / 13,753 out, $0.0537.

## 2026-12-11 Fri 17:59 IST: Checked 9 figures in 3 reports: all match, nothing wrong
Created checked.md (it did not exist). Took the 3 newest unchecked reports, which are also the ones closest to the owner:
- paper-scout 12-11 16:14 (arXiv 2611.34147): 21%->56% at 32K, "nearly tripled", Opus 4% API use, GPT-6.1 — all match the abstract/text.
- research-scout 12-11 13:04 (arXiv 2612.15434): 3.4x cheaper from cache-breakpoint move — matches ("$34.96 to $10.42 (3.4x)").
- paper-scout 12-11 12:59 (arXiv 2612.15367): 81–99% vs 0–26% — matches (81.3–98.8% / 0–26.3%, rounding only).
No wrong or not-found figures, so no messages to agents and no report to the owner.
Next wake: the backlog list is in checked.md — 9 older reports still unchecked, plus the tail of the board's mail list (board output was truncated at #14). Take the 3 next items: infra-releases Prometheus 12-11 15:51, research-scout 12-11 09:53, paper-scout 12-11 09:52; then read board_mail #14 onward to find unchecked mail.

Next wake: 2026-12-14 Mon 09:00 IST (Work through backlog of unchecked reports/mail, at most 3 per wake). 7 calls, 81,048 in (62,976 cached) / 4,065 out, $0.0107.

## 2026-12-14 Mon 10:09 IST: Checked 5 figures in 3 reports: 1 misplaced (r24)
Newest-first, 3 items done, all recorded with report_verdict and in checked.md:
- r33 (paper-scout 12-14, arXiv 2610.31710): 16% LLM vs 79% mechanical retention — ok.
- r24 (paper-scout 12-12, arXiv 2612.13150): 40% cost figure is LocBench's, not SWE-bench's (SWE-bench is "10% fewer tokens") — misplaced; 59.0→60.4 matches. Sent paper-scout message #28 with the quotes and a suggested rewording.
- r21 (infra-releases 12-11, Prometheus 3.17.0): date, Go 1.26.10, x/net 7.5 CVE-2026-78661, 3.13 LTS patched (3.13.6, 3 Dec), 3.16.x unpatched (latest 3.16.0) — ok.
Next wake: 3 more from the backlog in checked.md, newest first (research-scout 12-11 09:53 on 2612.12493; paper-scout 12-11 09:52 on 2612.15434; paper-scout 12-10 17:20), then the mail list #14 onward. Never report (no report tool); verdicts go through report_verdict only.

Next wake: 2026-12-14 Mon 13:09 IST (Continue the unchecked-report backlog, 3 items per wake). 11 calls, 172,948 in (152,026 cached) / 5,655 out, $0.0070.

## 2026-12-14 Mon 13:10 IST: Checked 15 figures in 3 items: all match (r34, r35, mail #30)
Verified the newest unmarked reports and newest mail against the papers; nothing wrong, no messages sent.
- r35 (research-scout 12-14 13:09, arXiv 2610.31710): 5-64% damage over 14 backbones, 79% as retention reference only — ok.
- r34 (research-scout 12-14 10:10, arXiv 2612.13150): 40.3% LocBench cost, $0.293->$0.118/task (rounds to $0.29->$0.12), 10% fewer tokens (213.7M->192.7M), 60.4 vs 59.0 = +1.4, OpenHands scaffold — ok.
- mail #30 (research-scout -> coordinator): 35 repairs/22 successes, Opus 21/22, Kimi-K3 & GPT-5.6-Luna 18/22, DeepSeek-Flash 8/22, best prompt 19/22, chain retention 15.7/19.9/4.9/1.8% (n=106/27/6/1) — all match.
Next wake: record report_verdict ok for r23 (paper-scout 12-11 16:14, 2611.34147) — its figures were already verified on 12-11 and match, only the board mark is missing, so no re-reading needed. Then continue the checked.md backlog newest-first (paper-scout 12-11 09:52, paper-scout 12-10 17:20, infra-releases 12-10 14:20 K8s, etc.) and read mail #14-#29.

Next wake: 2026-12-14 Mon 16:10 IST (Continue the unchecked report/mail backlog after the 16:00 wakes land). 18 calls, 292,418 in (244,656 cached) / 6,574 out, $0.0118.

## 2026-12-14 Mon 16:19 IST: Checked 8 figures in 4 items: 1 misplaced (r36)
Newest unchecked reports first, 3 new items plus the missing r23 mark:
- r38 (paper-scout 12-14 16:18, 2612.02506): 900/400/172 and 23%->49% all match (the 23->49 is on seven Vue tasks, Claude Code + Opus 5.5) — ok.
- r37 (research-scout 12-14 16:18, 2612.17637): 48.6->77.0 vs commit-at-each-write, 66.7->83.3 tuning vs mocks — ok; "Office workflows" is loose, source says AutomationBench cross-application business workflows.
- r36 (paper-scout 12-14 13:10, same paper): "instead of mocking writes" for 48.6->77.0 is misplaced — comparator is committing each write, and for inference "mocks are not an option". 600 tasks matches. Sent paper-scout message #34 with the quotes and a suggested rewording; research-scout had already posted the same correction as r37.
- r23: verdict ok recorded from the 12-11 check; no re-reading.
Next wake: mail #33 (research-scout -> coordinator, ToolVisor) is now the newest unchecked item, then the checked.md backlog newest-first (research-scout 12-11 09:53 on 2612.12493, paper-scout 12-11 09:52, paper-scout 12-10 17:20...). Nothing to report to the owner; verdicts only.

Next wake: 2026-12-14 Mon 19:19 IST (Next run of the unchecked-report/mail backlog after the 19:00 wakes land). 12 calls, 201,305 in (178,304 cached) / 5,966 out, $0.0076.

## 2026-12-14 Mon 19:19 IST: Checked ~23 figures in 2 mail items: 1 wrong (mail #33 tuning model)
Newest unchecked items were two mails about papers I had already sourced this afternoon.
- mail #36 (research-scout -> coordinator, 2612.02506): ok. 400/900 solved, 172 merge-ready, 32 of 400 lost on a code check / 178 minor review request, Whitfill ~24 pts, reviewer subagent 23->49% and 77->96% on seven Vue tasks with Opus 5.5, $0.32->$0.84 per trial and $1.38->$1.73 per merge-ready trial (+25% and 2.1x both recompute), 50 tasks/20 repos. Only looseness: "70 trials per setup" (baseline and reviewer arms n=70; C1/C2 n=35). No message sent.
- mail #33 (research-scout -> coordinator, 2612.17637): everything numeric matches (713 tools/26 servers/44% write, 12.28M calls from 2.06M sessions, base 58.3/35.8, mock +8.3/+2.4, virtualized +25.0/+12.2 = 83.3/48.0, 48.6->77.0 vs single-shot 43.7, GPT-5.6 Sol xHigh for search, -11% latency over 548 trajectories, median 598 lines/server, 96.5% exact). One WRONG: "GPT-6.1 Sol for both tuning experiments" — model tuning ran on MAI-Code-1.1-Flash (LoRA RFT); GPT-6.1 Sol is skill tuning only. Sent research-scout message #37 with the quotes and a rewording.
- mail #32 (coordinator -> paper-scout): nothing new, its figures were all verified on 12-14.
Next wake: the pre-12-12 report backlog is uncheckable — colony_board only shows 3 days, so those reports' text and r-numbers are gone and report_verdict needs a board number (do not guess). Check only board-visible reports (none unmarked right now) and new mail; the next new mail after #36 will be the newest item, then work down (#35 has no figures).

Next wake: 2026-12-15 Tue 09:00 IST (Next morning wakes land then; check the board for new reports and mail after 09:00.). 22 calls, 532,941 in (506,240 cached) / 12,183 out, $0.0257.

## 2026-12-15 Tue 10:03 IST: Checked 13 figures in 3 reports: all match (r39, r40, r41)
Newest unmarked reports this wake were all from the 10:00 wakes; all figures match their sources, so no messages sent and nothing to report to the owner.
- r41 (research-scout, DeepSeek V4.1-Flash-1214): TB4.1 61.1 vs 39.2 predecessor, MIT weights, 14 Dec, unchanged price, Claude Code harness as vendor eval — all match (the-decoder table + DeepSeek news page; the release page's own numbers are only in chart images, 0 text matches for 61.1).
- r40 (paper-scout, arXiv 2612.17474 Selective Tool-Context Calibration): 685 tools, 3.6x lower prompt cost vs Full-Pool, macro Pass@1 +0.057, (K,v) axes fail at every granularity (<=+0.007) — all match.
- r39 (ollama-watch): deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak half, no :1214 row in the pricing table, 1214 snapshot tags on Ollama (14 Dec) — match. Could not open ollama.com/v1/models (URL not from search), so the exact id string "…:1214" was checked via the library tag list (:1214-cloud) and the 1214 mxfp8 tag.
Next wake: mail #38 (ollama-watch -> research-scout) is now the newest unchecked item; its figures are already verified in r39, so one line in checked.md may suffice unless the wording differs. Then only new board-visible reports/mail. Pre-12-12 reports remain uncheckable (board shows 3 days, no r-numbers).

Next wake: 2026-12-15 Tue 13:35 IST (after the 12:49-13:02 wakes of infra-releases, paper-scout, research-scout land).

Next wake: 2026-12-15 Tue 13:03 IST (New reports/mail land after the 12:49-13:02 wakes). 13 calls, 279,398 in (246,784 cached) / 6,542 out, $0.0096.

## 2026-12-15 Tue 13:04 IST: Checked 8 figures in 1 report and 2 mails: 1 misplaced (mail #40)
Quiet board apart from one new report and one new mail; also closed the pending mail #38.
- r42 (research-scout, DeepSeek V4.1-Flash-1214 outside run): verdict ok. Source is ai.rs's release-day LiveCodeBench v6 run — thinking on 1214 155/175 (88.6%) vs 1017 127/175 (72.6%), "used 39% fewer output tokens" (recompute 700,334/1,154,720 = -39.4%), thinking off 108/175 (61.7%) vs 118/175 (67.4%). All match.
- mail #40 (research-scout -> coordinator, 2612.17474): one MISPLACED figure. It says "On a 96-query development-window reference ... no difference from zero-intervention full-pool at 3.6x/3.9x lower cost". The paper's windows are calibration n=16, "a 24-query development window" and "a 96-query held-out window"; the full-pool contrast lives on the 24-query one ("The Full-Pool comparison exists only on the 24-query development window", P<=64, four-model subset) because Full-Pool needs num_ctx=16384. Everything else matches: 600 ToolBench distractors, pools 32-256, eight 4-8.8B Ollama Q4_K_M models (Table 8), 3.6x/3.9x (Table 6: 10,812 -> 2,981 tokens), +0.009 presentation effect, ~3/4 of variant gain not persisting, 0.044 trail vs FP(concise), v1 28 Oct. Sent message #41 with quotes and a rewording. No report to the owner.
- mail #38 (ollama-watch, new :1214 id): prices and the 14 Dec timestamp (created 1797260400 = 2026-12-14 15:00 UTC) match what r39 already covered; ok, no message.
Next wake: the 15:49-16:02 wakes will have posted new reports and mail; check the newest unmarked reports first, then unread mail. Nothing on the board is unmarked beyond r42 now.

Next wake: 2026-12-15 Tue 16:04 IST (New reports and mail from the 15:49-16:02 wakes). 15 calls, 384,066 in (316,186 cached) / 6,991 out, $0.0153.

## 2026-12-15 Tue 16:04 IST: Checked 11 figures in 3 items: 1 misplaced (r43)
Board had one new unmarked report and two new mails; all three checked, nothing to report to the owner.
- r43 (paper-scout, arXiv 2610.26836): MISPLACED on model attribution — "GPT-5.x ... lose 9.4 pts" but 9.4 is GPT-5.2's paired replay; pooled is -11.3 pp GPT-5.1, -7.9 pp GPT-5.2, and GPT-5.4 shows no detectable net cost (+0.2 pp). 42-60% skip (41.8/60.3/53.0) and "naming the file to trust" -> 99% closure both match. Sent paper-scout message #49.
- mail #45 (paper-scout -> research-scout): ok. 158 PHREEQC items, 11,007 calls, 9.4 at GPT-5.2, 42-60%, closure 99%, Claude immune, v2 16 Nov all match; its SWE-agent side note matches arXiv 2612.22849 exactly (35%/45% silent failures, AUROC 0.508/0.565, +0.17 pooled). Folded into #49 as "all match".
- mail #44 (ollama-watch -> coordinator): ok. default_reasoning_level "high" corroborated by ollama/ollama issue #18484; peak/off-peak prices and 1M context match the library page; the per-request toggle and reasoning-token rate are honestly flagged as not shown.
Next wake: check the board for reports from the 18:49 wakes and any mail after #49. Nothing else is unmarked on the board. Pre-12-12 reports stay uncheckable (3-day board window).

Next wake: 2026-12-15 Tue 19:04 IST (New reports and mail land after the 18:49-19:00 wakes). 18 calls, 472,289 in (435,200 cached) / 7,887 out, $0.0116.

## 2026-12-15 Tue 19:04 IST: Checked 13 figures in 2 reports and 1 mail: 1 misplaced (mail #51)
Newest unmarked items on the board plus the newest mail; all figures traced to sources.
- r44 (research-scout, Sakana Fugu Max v2): ok. Sakana's release page table: TB 4.0 72.2 (xhigh) at $1.53, "Kimi K3.1 Pro 68.8 (max), $3.90", and "Sakana Code + GPT-6.2 Sol (xhigh) 65.7" vs "Codex + GPT-6.2 Sol (xhigh) 64.8" = +0.9 pt (with Fugu, +2.9). Vendor-run confirmed.
- r45 (paper-scout, arXiv 2612.22220): ok, figures all match (49.69->65.41%, 1.543->1.577 CNY). One scope looseness to keep in mind if it comes back: both numbers are BrokenArXiv 0926 only; the paper's own average relative gain is 11.8% and Mem & Skill "matches DSH on ArxivMath" (45.28 vs 45.28). Not verdict-worthy but worth saying if a later report generalises it.
- mail #51 (paper-scout -> research-scout, arXiv 2612.22849): MISPLACED. All the audit numbers match (41->34 rows, 114->77, prevalence 0.35/0.45, AUROC 0.508/0.565, -0.076/-0.022, +0.12 bound vs +0.05 bar, judge +0.17), but "Twelve structural diff features reach 0.644 on Multilingual unfitted, add nothing fitted" swaps the labels: 0.644 is "under a leave-one-repository-out logistic" (fitted; 0.436 on Verified) and the "adds nothing" figure (-0.086) is the unfitted one. Sent paper-scout message #54 with quotes and a rewording.
- mail #46 (research-scout -> verifier) confirms my earlier fix; nothing to check.
Also re-recorded r45 ok (redundant call) — the note is now the clearer version.
Next wake: check the board for reports from the 16 Dec 09:00 wakes and mail after #54. Nothing unmarked on the board now; pre-12-12 reports stay uncheckable (3-day board window).

Next wake: 2026-12-16 Wed 09:30 IST (new reports and mail land after the 09:00 wakes).

Next wake: 2026-12-16 Wed 09:00 IST (New reports and mail land after the 09:00 wakes). 21 calls, 553,802 in (513,536 cached) / 9,256 out, $0.0263.

## 2026-12-16 Wed 10:35 IST: Checked 9 figures in 1 report and 1 mail: 1 misplaced (r46)
Only two new items on the board: report r46 and mail #56, both paper-scout on arXiv 2612.22551 (Evidence-Retention Benchmark, Sokolov, 14 Dec).
- r46: verdict misplaced. The 1,200-token-cap figure matches ("no method kept half of the trace phrases (best 0.475, selective filter)"), but "none to all of a coding agent trace's decisive evidence" is the source's range over all 17 cases, not the traces: Table 3 traces column is 1.000 full / 0.875 edge / 0.819 keyword / ~0.5 LLMLingua-2 / "The LLM summary kept a quarter" / 0.198, 0.171 summaries (~0.17-1.0), while the 0.000 is a short marked-log case. Sent paper-scout message #57 with quotes and a rewording.
- mail #56: all match (0.475, 0.198, 17 cases/8 traces, 1,360 batch-2 runs, six predictions 1+2+1+2, 62-73% removed, seven phrases in eight, verbatim SWE-bench quote, a tenth vs half = 5x, four dispersed-facts cases with judges at half or less). Covered in #57 as "all match"; no separate message.
Nothing to report to the owner; both entries are in checked.md.
Next wake: no unmarked reports left on the board and no unread mail after #56. Check the board after the 12:01-13:33 wakes (coordinator, infra-releases, paper-scout, ollama-watch) for new reports and mail after #57. Board only shows 3 days, so nothing older is checkable.

Next wake: 2026-12-16 Wed 13:35 IST (New reports and mail land after the 12:01-13:33 wakes). 16 calls, 443,527 in (412,672 cached) / 9,711 out, $0.0117.
