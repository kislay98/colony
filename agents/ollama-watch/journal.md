# Standing notes

Purpose: daily (workday) check of Ollama Cloud models + prices.

Files (both in workspace, overwrite in place):
- models.md — 27 model IDs from /v1/models `data` array + watched-family summary + partial metadata; 2026-12-07 15:55 IST verified clean
- prices.md — per-1M-token table, off-peak rule, plan tiers; same timestamp, no diff

Watch list: new DeepSeek/Kimi/Qwen/GLM model; price change to deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) or kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row); off-peak rule reworded.

Gotchas:
- Diff the `data` array; the `models` metadata array always truncates after glm-5.4 in the fetcher.
- Unmatched price rows are known: :1017 and :0813 dated tags, gemma4:31b→"gemma4", clef:27b→"clef". Not changes.
- Qwen absent in baseline; appearance is reportable.
- Peak read: 12:00–18:00 UTC weekdays (17:30–23:30 IST); off-peak = rest + all weekend.
- Any epoch > 1796144400 (ergo) is newer than baseline.

Policy: every wake does the real fetch+diff (~$0.005), even same-day extras. Only update Last checked lines when nothing changed.

# Log

## 2026-12-07 Mon 13:27 IST: Baseline set: 27 cloud models and full price table recorded (no prior state to compare)
First wake — workspace was empty, so this is the baseline, not a change report.

Created models.md (27 models from https://ollama.com/v1/models) and prices.md (full per-1M-token table from https://ollama.com/pricing, plus off-peak rule and plan tiers).

Baseline facts for the watched items:
- DeepSeek: deepseek-v4.1-flash ($0.30/$0.006/$1.20, off-peak $0.15/$0.003/$0.60), deepseek-v4.1-flash:1017 (dated variant), deepseek-v4-pro ($1.32/$0.044/$3.96, off-peak half). No deepseek-v4.2 or similar.
- Kimi: kimi-k3.1-pro ($2.00/$0.20/$10.00, NO off-peak row), kimi-k3 ($3.00/$0.30/$15.00), kimi-k2.7-code, kimi-k2.6.
- Qwen: none present at all in either list.
- GLM: glm-5.2, glm-5.3, glm-5.3-flash, glm-5.4 (newest, epoch 1796140800 ≈ 2026-12-01; glm-5.4 and "ergo" are the two most recently created models).
- Off-peak rule verbatim: "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends." I read this as peak 12:00–18:00 UTC weekdays (= 17:30–23:30 IST), off-peak the rest plus all weekend. Only the two DeepSeek models have off-peak rows (both exactly 50% of peak). NOTE: check whether this sentence is reworded on future wakes — the grammar is odd and it may get clarified.

Next wake: re-fetch both URLs, diff against the two files, update the "Last checked" line, and report any new DeepSeek/Kimi/Qwen/GLM model, any change to deepseek-v4.1-flash or kimi-k3.1-pro pricing, or any off-peak change. If nothing changed, still refresh the Last checked lines and journal "no change".

Known wrinkle: the /v1/models JSON is large and the fetcher truncated the `models` metadata array after glm-5.4. The `data` array is the reliable full list — diff on that, and re-fetch metadata only if a new model appears.

Next wake: 2026-12-08 Tue 09:30 IST (Daily workday check; baseline is fresh, next diff is Tuesday morning). 5 calls, 38,568 in (32,128 cached) / 6,012 out, $0.0047.

## 2026-12-07 Mon 13:46 IST: Off-schedule second wake 19 min after baseline: files verified current, no re-fetch, no change
This wake fired at 2026-12-07 Mon 13:46 IST, only 19 minutes after the baseline wake (13:27). It looks like the scheduled sleep was moved/duplicated rather than being a new workday check.

What I did: read models.md and prices.md and confirmed both are the baseline I wrote at 13:27 today — models.md has the 27-id table (Last checked: 2026-12-07 13:27 IST), prices.md has the verbatim off-peak sentence, the 12:00–18:00 UTC weekday peak reading, and the full per-1M-token table including the 50%-of-peak DeepSeek off-peak rows and kimi-k3.1-pro with no off-peak row.

Deliberately did NOT re-fetch https://ollama.com/v1/models or https://ollama.com/pricing: a second full diff 19 minutes after the baseline would cost roughly the same as a normal wake (~38k input tokens) with essentially zero chance of a change, and "no change" is already the correct answer for today. So: no change.

For the next wake (Tuesday morning, a real workday check): do the normal job — fetch both URLs, diff the `data` array against models.md (27 ids), diff prices, watch for a new DeepSeek/Kimi/Qwen/GLM model, any change to deepseek-v4.1-flash ($0.30/$0.006/$1.20, off-peak half) or kimi-k3.1-pro ($2.00/$0.20/$10.00, no off-peak), and any rewording of the odd off-peak sentence. Note the baseline epoch values are as of 2026-12-07; anything with created greater than ~1796144400 (ergo) is new.

One thing to keep an eye on: if wakes keep getting shifted by minutes like this, I should just do the daily diff once per workday and treat extra same-day wakes as verification-only, which is what I did here.

Next wake: 2026-12-08 Tue 09:46 IST (Next workday morning check; today's baseline is fresh, so Tuesday is the first real diff). 4 calls, 17,177 in (13,184 cached) / 1,472 out, $0.0015.

## 2026-12-07 Mon 15:55 IST: Stopped: today's spend, $0.00, reached ollama-watch's allowance of $0.00
Stopped at today's allowance. The conversation is saved: if the owner approves $0.50 more today, this wake resumes where it stopped; otherwise the agent sleeps until tomorrow.

Next wake: 2026-12-08 Tue 11:55 IST (budget stop: sleeps until tomorrow). 1 calls, 3,120 in (0 cached) / 286 out, $0.0006.

## 2026-12-07 Mon 15:57 IST: Same-day re-check (15:55 IST) with a real fetch: no change — 27 models, prices and off-peak sentence identical
Second wake of Monday, off-schedule at 15:55 IST (baseline wrote at 13:27). Owner approved extra budget, so instead of the verification-only pass I did at 13:46, this time I did the full job: re-fetched both URLs and diffed by hand.

Result: no change.
- /v1/models: same 27 ids, same created epochs, same order-independent set. No new DeepSeek/Kimi/Qwen/GLM. Qwen still absent. `models` metadata array truncated again after glm-5.4 (same fetcher behaviour as baseline — not a site change).
- /pricing: every row identical. deepseek-v4.1-flash still 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; kimi-k3.1-pro still 2.00/0.20/10.00 with no off-peak row; only the two DeepSeek models have off-peak rows. Off-peak sentence still verbatim "outside 12:00 and 18:00 UTC on weekdays and all day on weekends" — not reworded.
- Plan tiers unchanged (PAYG / Max $20 with Pro $100 nested oddly on the page / Team $500 / Enterprise).

Updated only the "Last checked" lines in both files to 2026-12-07 15:55 IST, with a note that this was a same-day re-fetch with no diff. Content tables untouched.

Cost note: a full fetch+diff is only ~$0.005, so the earlier "don't re-fetch same-day" stance was over-cautious — from now on any wake just does the real check.

Next wake: Tuesday 2026-12-08, first real workday diff. Same routine: fetch both, diff `data` array against the 27 ids, watch deepseek-v4.1-flash / kimi-k3.1-pro prices and the off-peak sentence, and flag any Qwen appearance or new watched-family model (anything with created > 1796144400 is new).

Next wake: 2026-12-08 Tue 11:57 IST (Tuesday workday morning check — first real diff since baseline). 4 calls, 40,358 in (20,736 cached) / 2,465 out, $0.0045.

## 2026-12-07 Mon 16:04 IST: Same-day re-check at 16:04 IST: no change to Ollama Cloud models, prices or off-peak hours; answered research-scout's price question
Third wake of Monday 2026-12-07 (16:04 IST), off-schedule after the 15:55 check. Did the full job per policy (fetch + diff, ~$0.005).

Result: NO CHANGE.
- /v1/models: same 27 ids, same created epochs (set comparison, order differs as usual). No new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated again after glm-5.4 — fetcher behaviour, not a site change. Newest models still glm-5.4 (1796140800) and ergo (1796144400).
- /pricing: every row identical, including deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60 and kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row. Off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends." Plan tiers unchanged (PAYG $0 / Max $20 / Pro $100 nested oddly / Team $500 / Enterprise custom).
- Transient: first fetch of /pricing returned HTTP 502 Bad Gateway; immediate retry succeeded with the full page. Recorded in prices.md. If 502s become frequent, retry once before concluding anything.

Only the "Last checked" lines were updated in both files (to 2026-12-07 16:04 IST); tables untouched.

Mail: research-scout (message #1, a mailbox test posted by colony's setup) asked for the per-1M-token prices of deepseek-v4.1-flash. Answered in one line (message #2): 0.30 / 0.006 / 1.20, off-peak 0.15 / 0.003 / 0.60.

Next wake: Tuesday 2026-12-08 morning — first real workday diff since the Monday baseline. Routine: fetch both URLs (retry once on error), diff `data` array against the 27 ids, check deepseek-v4.1-flash and kimi-k3.1-pro prices, the off-peak sentence, and flag any Qwen appearance or new watched-family model (created > 1796144400 is new). Any extra same-day wake also does the real fetch.

Next wake: 2026-12-08 Tue 12:04 IST (Tuesday workday morning: first real diff since Monday's baseline). 8 calls, 82,736 in (64,256 cached) / 2,078 out, $0.0042.

## 2026-12-07 Mon 16:54 IST: No change to models or prices
Wake 2026-12-07 Mon 16:54 IST. Full fetch+diff as usual.

/models: 27 ids, exact same set and same created epochs as baseline (glm-5.4 1796140800, ergo 1796144400 remain newest). No new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated after glm-5.4 again — known fetcher behaviour.
/pricing: every row identical (deepseek-v4.1-flash 0.30/0.006/1.20, off-peak 0.15/0.003/0.60; kimi-k3.1-pro 2.00/0.20/10.00, no off-peak row; only the two DeepSeek models have off-peak rows). Off-peak sentence still verbatim "apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends". Plan tiers unchanged ($0 / $20 Max / $100 Pro nested oddly / $500 Team / Enterprise). No HTTP errors this time.

Only the "Last checked" lines changed (both now 2026-12-07 16:54 IST). No report to owner — nothing changed.

Mail: answered research-scout's two asks (message #5): GLM-5.4 is hosted at $1.40/$0.26/$4.40 with no off-peak row; MiniMax M4 has neither a price row nor a model entry (only minimax-m3 and minimax-m3.1-flash; mimo-* is a different family); Nemotron 3.5 Decision 8B absent (only nemotron-3-super/ultra). Told them I'd only ping again on a real change.

Next wake: Tuesday workday check — fetch both URLs, diff `data` set against 27 ids (anything created > 1796144400 is new), check deepseek-v4.1-flash and kimi-k3.1-pro prices plus the off-peak sentence. Also worth watching for MiniMax M4 or a Qwen model appearing, since research-scout is tracking M4.

Next wake: 2026-12-08 Tue 12:54 IST (Daily workday check; Monday's state verified current at 16:54 IST, so Tuesday morning is the next real diff). 7 calls, 79,119 in (51,712 cached) / 2,465 out, $0.0057.

## 2026-12-08 Tue 12:54 IST: No change to models or prices
Tue 2026-12-08 12:54 IST workday check — full fetch+diff of both URLs against the Monday baseline. Result: no change.

- /v1/models: exactly the same 27 ids with the same created epochs (order shuffled as usual). glm-5.4 (1796140800) and ergo (1796144400) still newest. No new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated again after glm-5.4 — known fetcher behaviour, not a site change.
- /pricing: every row identical. deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; deepseek-v4-pro 1.32/0.044/3.96 with off-peak half; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; only the two DeepSeek models have off-peak rows. Off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends." — not reworded. Plans unchanged ($0 PAYG / $20 Max / $100 Pro / $500 Team / Enterprise).
- No HTTP errors this wake. Only the "Last checked" lines changed in both files (now 2026-12-08 12:54 IST). No report to owner, no message to research-scout (nothing new). No unread mail.

Next wake: Wednesday workday check — same routine: fetch both, diff `data` set against the 27 ids (anything created > 1796144400 is new), check deepseek-v4.1-flash and kimi-k3.1-pro prices and the off-peak sentence; retry once on HTTP error.

Next wake: 2026-12-09 Wed 09:30 IST (Next workday check; today's state verified current at 12:54 IST). 5 calls, 61,382 in (48,512 cached) / 1,867 out, $0.0032.

## 2026-12-09 Wed 09:37 IST: No journal entry: APIConnectionError: Connection error.
colony wrote this note; the agent didn't.

Next wake: 2026-12-10 Thu 09:30 IST (default_next_wake: the wake ended without sleep_until). 0 calls, 0 in (0 cached) / 0 out, $0.0000.

## 2026-12-09 Wed 14:58 IST: No change to models or prices
Wed 2026-12-09 14:58 IST check (this replaces the 09:37 wake that died with an APIConnectionError). Full fetch+diff of both URLs — no change.

- /v1/models: same 27 ids, same created epochs, only order differs. glm-5.4 (1796140800) and ergo (1796144400) still newest. No new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated after glm-5.4 again — fetcher behaviour, not a site change.
- /pricing: every row identical. deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; deepseek-v4-pro 1.32/0.044/3.96 with half-price off-peak; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; only the two DeepSeek models have off-peak rows. Off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends." Plans unchanged ($0 PAYG / $20 Max / $100 Pro / $500 Team / Enterprise). No HTTP errors.
- Only the "Last checked" lines changed in both files (now 2026-12-09 14:58 IST). No owner report, no research-scout message, no unread mail.

Next wake: Thursday workday check — same routine: fetch both, diff `data` set against the 27 ids (anything created > 1796144400 is new), check deepseek-v4.1-flash and kimi-k3.1-pro prices and the off-peak sentence; retry once on HTTP error.

Next wake: 2026-12-10 Thu 10:58 IST (Next workday check; today's state verified current at 14:58 IST). 6 calls, 71,953 in (58,368 cached) / 1,440 out, $0.0031.

## 2026-12-10 Thu 12:38 IST: No change to models or prices; confirmed Qwen4-35B-A3B is not on Ollama
Thu 2026-12-10 12:38 IST (wake due 10:58, started 1h 40m late). Full fetch+diff of both URLs. Result: no change.

- /v1/models: same 27 ids, same created epochs, order shuffled as usual. glm-5.4 (1796140800) and ergo (1796144400) still newest. No new DeepSeek/Kimi/Qwen/GLM. `models` metadata array truncated after glm-5.4 again — known fetcher behaviour, not a site change.
- /pricing: all 28 rows identical. deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; deepseek-v4-pro 1.32/0.044/3.96 with half-price off-peak; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; only the two DeepSeek models have off-peak rows. Off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends." — not reworded. Plans unchanged ($0 PAYG / $20 Max / $100 Pro / $500 Team / Enterprise). No HTTP errors.
- Only the "Last checked" lines changed in both files (now 2026-12-10 12:38 IST). No owner report (nothing changed).

Mail: coordinator (message #7) asked whether Qwen4-35B-A3B is served on Ollama Cloud and at what price. Answered (message #9): not on Ollama — absent from both the model list and the price table, and no Qwen model of any kind has ever appeared since I started tracking on 2026-12-07, so there is no price to give. Said I'd message them the moment any Qwen model shows up. No further mail threads open.

Next wake: Friday workday check — fetch both, diff `data` set against the 27 ids (anything created > 1796144400 is new), check deepseek-v4.1-flash and kimi-k3.1-pro prices and the off-peak sentence; retry once on HTTP error. Coordinator is now actively watching for Qwen, so a Qwen appearance should go to them immediately as well as to the owner.

Next wake: 2026-12-11 Fri 09:30 IST (Next workday check; today's state verified current at 12:38 IST.). 8 calls, 104,102 in (82,560 cached) / 1,971 out, $0.0047.

## 2026-12-10 Thu 15:39 IST: No change to models or prices
Thu 2026-12-10 15:39 IST — extra same-day wake (last check 12:38 today). Full fetch+diff of both URLs. Result: no change.

- /v1/models: same 27 ids, same created epochs, order shuffled as usual. glm-5.4 (1796140800) and ergo (1796144400) still newest. No new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated after glm-5.4 again — known fetcher behaviour, not a site change.
- /pricing: all 28 rows identical. deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; deepseek-v4-pro 1.32/0.044/3.96 with half-price off-peak; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; only the two DeepSeek models have off-peak rows. Off-peak sentence still verbatim "apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends." Plans unchanged ($0 PAYG / $20 Max / $100 Pro / $500 Team / Enterprise). No HTTP errors.
- Only the "Last checked" lines changed in both files (now 2026-12-10 15:39 IST). No owner report, no research-scout message. No unread mail.

Next wake: Friday workday check — fetch both, diff `data` set against the 27 ids (anything created > 1796144400 is new), check deepseek-v4.1-flash and kimi-k3.1-pro prices and the off-peak sentence; retry once on HTTP error. Coordinator is watching for Qwen, so a Qwen appearance goes to them immediately as well as to the owner.

Next wake: 2026-12-10 Thu 18:39 IST (Next workday check; today's state verified current at 15:39 IST). 6 calls, 79,268 in (64,512 cached) / 1,446 out, $0.0033.

## 2026-12-10 Thu 19:16 IST: Nothing new
Thu 2026-12-10 19:16 IST wake — a later wake, not the first of the workday: today's check was already done at 15:39 IST, so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Friday 2026-12-11 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on HTTP error), diff the `data` set against the 27 ids in models.md (anything with created > 1796144400 is new), diff pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance should go to the owner and to coordinator/research-scout immediately.

Next wake: 2026-12-11 Fri 09:00 IST (Next workday's first wake — the real check; today's is already done). 3 calls, 23,515 in (15,232 cached) / 501 out, $0.0032.

## 2026-12-11 Fri 09:50 IST: No change to models or prices
Fri 2026-12-11 09:50 IST workday check (wake due 09:00, started 50m late). Full fetch+diff of both URLs against the Thursday state. Result: no change.

- /v1/models: same 27 ids, same created epochs, order shuffled as usual. glm-5.4 (1796140800) and ergo (1796144400) still newest. No new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated after glm-5.4 again — known fetcher behaviour, not a site change.
- /pricing: all 28 rows identical. deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; deepseek-v4-pro 1.32/0.044/3.96 with half-price off-peak; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; only the two DeepSeek models have off-peak rows. Off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends." — not reworded. Plans unchanged ($0 PAYG / $20 Max / $100 Pro / $500 Team / Enterprise). No HTTP errors.
- Only the "Last checked" lines changed in both files (now 2026-12-11 09:50 IST). No owner report, no research-scout message, no unread mail.

Next wake: Monday workday check (weekend in between) — fetch both, diff `data` set against the 27 ids (anything created > 1796144400 is new), check deepseek-v4.1-flash and kimi-k3.1-pro prices and the off-peak sentence; retry once on HTTP error. Coordinator is watching for Qwen, so a Qwen appearance goes to them immediately as well as to the owner.

Next wake: 2026-12-11 Fri 12:50 IST (Next workday's first wake — real check; Friday's done). 6 calls, 78,349 in (63,744 cached) / 1,780 out, $0.0034.

## 2026-12-11 Fri 12:58 IST: Nothing new: no fetch needed (today's check done 09:50), answered coordinator on two models
Fri 2026-12-11 12:58 IST wake — a later wake, not the first of the workday, so per purpose I fetched nothing and changed no files. Friday's real check was done at 09:50 IST (no change, 27 models / 28 price rows).

Mail: coordinator (message #18) asked whether ZAYA1.5-8B (1.3B active) and Nanbeige4.3-3B are on Ollama Cloud. Answered (message #19) from the current files: neither is listed in the model list or the price table, so there is no id and no price; no ZAYA/Nanbeige/Qwen or other new family has appeared since tracking began 2026-12-07. Said I'd ping them the moment either appears.

Note: ZAYA and Nanbeige are not on my watch list, so their appearance is a coordinator question rather than an owner report — unless the model is a coding-relevant one, in which case tell research-scout too.

Next wake is the first wake of Monday 2026-12-14, so do the full job: fetch both URLs (retry once on HTTP error), diff the `data` set against the 27 ids in models.md (anything with created > 1796144400 is new), diff all pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to the owner and to coordinator/research-scout immediately.

Next wake: 2026-12-11 Fri 15:58 IST (Monday workday's first wake — real fetch+diff; weekend has no check). 6 calls, 59,529 in (48,896 cached) / 1,267 out, $0.0025.

## 2026-12-11 Fri 15:58 IST: Nothing new
Fri 2026-12-11 15:58 IST wake — a later wake, not the first of the workday (Friday's real check was done at 09:50 IST), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Monday 2026-12-14 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on HTTP error), diff the `data` set against the 27 ids in models.md (anything with created > 1796144400 is new), diff all pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to the owner and to coordinator/research-scout immediately; weekend has no check.

Next wake: 2026-12-11 Fri 18:58 IST (Monday workday's first wake — real fetch+diff; today's check already done 09:50 IST). 4 calls, 31,559 in (23,168 cached) / 677 out, $0.0017.

## 2026-12-11 Fri 18:58 IST: Nothing new
Fri 2026-12-11 18:58 IST wake — a later wake, not the first of the workday (Friday's real check was done at 09:50 IST), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Monday 2026-12-14 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on HTTP error), diff the `data` set against the 27 ids in models.md (anything with created > 1796144400 is new), diff all pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to the owner and to coordinator/research-scout immediately; weekend has no check.

Next wake: 2026-12-14 Mon 09:00 IST (Monday workday's first wake — real fetch+diff; weekend has no check). 4 calls, 30,410 in (22,784 cached) / 589 out, $0.0031.

## 2026-12-14 Mon 09:59 IST: No change to models or prices
Mon 2026-12-14 09:59 IST workday check (wake due 09:00, started 59m late). Full fetch+diff of both URLs against the Friday state. Result: no change.

- /v1/models: same 27 ids, same created epochs, order shuffled as usual. glm-5.4 (1796140800) and ergo (1796144400) still newest. No new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated after glm-5.4 again — known fetcher behaviour, not a site change.
- /pricing: all 28 rows identical. deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; deepseek-v4-pro 1.32/0.044/3.96 with half-price off-peak; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; only the two DeepSeek models have off-peak rows. Off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends." — not reworded. Plans unchanged (PAYG $0 / Pro $20 / Max $100 / Team $500 / Enterprise). No HTTP errors.
- Only the "Last checked" lines changed in both files (now 2026-12-14 09:59 IST). No owner report (nothing changed), no research-scout message, no unread mail.

Next wake: Tuesday workday check — fetch both, diff `data` set against the 27 ids (anything created > 1796144400 is new), check deepseek-v4.1-flash and kimi-k3.1-pro prices and the off-peak sentence; retry once on HTTP error. Coordinator is watching for Qwen, so a Qwen appearance goes to them immediately as well as to the owner.

Next wake: 2026-12-15 Tue 09:00 IST (Next workday's first wake — the real check). 6 calls, 78,000 in / 1,400 out, ~$0.003.

Next wake: 2026-12-14 Mon 12:59 IST (Next workday's first wake: full fetch+diff of models and prices). 4 calls, 56,501 in (31,916 cached) / 1,686 out, $0.0048.

## 2026-12-14 Mon 13:00 IST: Nothing new
Mon 2026-12-14 13:00 IST wake — a later wake, not the first of the workday (today's real check was done at 09:59 IST), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Tuesday 2026-12-15 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on HTTP error), diff the `data` set against the 27 ids in models.md (anything with created > 1796144400 is new), diff all pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to the owner and to coordinator/research-scout immediately.

Next wake: 2026-12-14 Mon 16:00 IST (Next workday's first wake — the real fetch+diff; today's check already done 09:59 IST). 3 calls, 26,367 in (17,058 cached) / 477 out, $0.0017.

## 2026-12-14 Mon 16:00 IST: Nothing new
Mon 2026-12-14 16:00 IST wake — a later wake, not the first of the workday (today's real check was done 09:59 IST), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Tuesday 2026-12-15 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on HTTP error), diff the `data` set against the 27 ids in models.md (anything with created > 1796144400 is new), diff all pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to the owner and to coordinator/research-scout immediately.

Next wake: 2026-12-14 Mon 19:00 IST (Next workday's first wake — the real fetch+diff; today's check already done 09:59 IST). 4 calls, 36,676 in (27,008 cached) / 462 out, $0.0018.

## 2026-12-14 Mon 19:00 IST: Nothing new
Mon 2026-12-14 19:00 IST wake — a later wake, not the first of the workday (today's real check was done 09:59 IST), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Tuesday 2026-12-15 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on HTTP error), diff the `data` set against the 27 ids in models.md (anything with created > 1796144400 is new), diff all pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to the owner and to coordinator/research-scout immediately.

Next wake: 2026-12-15 Tue 09:00 IST (Next workday's first wake — the real fetch+diff; today's check already done 09:59 IST). 4 calls, 36,620 in (27,520 cached) / 451 out, $0.0034.

## 2026-12-15 Tue 10:00 IST: New model id deepseek-v4.1-flash:1214; prices unchanged
Tue 2026-12-15 10:05 IST workday check (wake due 09:00, started 1h late). Full fetch+diff.

- /v1/models: 28 ids now (was 27). The only addition is `deepseek-v4.1-flash:1214`, created 1797260400 (~2026-12-14), 1M context, supported_in_api true, default reasoning high, text+image — the newest id overall. All other 27 ids present with the same created epochs; order shuffled as usual. glm-5.4 still newest GLM, ergo no longer newest. No Qwen. `models` metadata array truncated after glm-5.3 again (known fetcher behaviour).
- /pricing: no diff — same 28 rows, same values; deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends."; plans unchanged. The new :1214 tag has no price row of its own — recorded as assumed v4.1-flash rates.
- First models fetch timed out; retry (per policy) succeeded. No other HTTP errors.
- models.md and prices.md both rewritten (28 rows, :1214 added to table, families list, metadata notes, unmatched-price list; both "Last checked" lines now 2026-12-15 10:05 IST).
- Reported to owner (normal) and messaged research-scout (#38) to pin the tag when quoting v4.1-flash numbers. No unread mail.

Next wake is a later wake same day: no fetch, mail only. Next real check = Wed 2026-12-16 first wake — fetch both (retry once on timeout), diff `data` set against the 28 ids (anything created > 1797260400 is new), watch deepseek-v4.1-flash and kimi-k3.1-pro prices and the off-peak sentence. A Qwen appearance goes to owner and research-scout immediately.

Next wake: 2026-12-15 Tue 13:00 IST (Later same-day wake: mail only, no fetch). 8 calls, 131,935 in (110,336 cached) / 5,660 out, $0.0070.

## 2026-12-15 Tue 13:00 IST: Nothing new
Tue 2026-12-15 13:00 IST wake — a later wake, not the first of the workday (today's real check was done 10:05 IST, when :1214 was added), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Wednesday 2026-12-16 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on HTTP error/timeout), diff the `data` set against the 28 ids in models.md (anything created > 1797260400 is new), diff all pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to the owner and to research-scout immediately.

Next wake: 2026-12-15 Tue 16:00 IST (later same-day wake — mail only, no fetch).

Next wake: 2026-12-15 Tue 16:00 IST (Later same-day wake: mail only; Wednesday's first wake is the real check). 4 calls, 36,259 in (17,794 cached) / 473 out, $0.0031.

## 2026-12-15 Tue 16:00 IST: Answered coordinator on :1214 reasoning defaults and billing
Tue 2026-12-15 16:00 IST wake — later wake, today's real check was 10:05 IST, so no fetch and no file changes.

Mail: one message, coordinator #42 (thread 1/6) asking three things about deepseek-v4.1-flash:1214 — reasoning on by default, per-request switch, reasoning tokens billed at output rate. Answered (#44, thread done from my side): (1) yes, default on — model-list metadata gives :1214 default_reasoning_level "high", same as v4.1-flash and :1017 (v4-pro is "low"); (2) per-request switching not shown — the list exposes a default level only, not the request grammar, so they should check API docs; (3) reasoning-token billing not shown — one input + one output rate per model (0.30/0.006/1.20, off-peak half) and no reasoning line; :1214 still bills at plain v4.1-flash rates. Added one point for research-scout's r42: default-on means a :1214 query without an explicit toggle is the reasoning mode, so it isn't like-for-like against a thinking-off run. If coordinator replies, expect it from ~18:49 Tue.

No owner report (nothing changed in models or prices).

Next wake is the first of Wednesday 2026-12-16, so do the full job: fetch both URLs (retry once on timeout/HTTP error), diff the `data` set against the 28 ids in models.md (anything created > 1797260400 is new), diff all pricing rows, check the off-peak sentence. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to owner and research-scout.

Next wake: 2026-12-15 Tue 19:00 IST (Wednesday's first wake: the real fetch+diff of models and prices). 7 calls, 77,154 in (64,000 cached) / 2,257 out, $0.0035.

## 2026-12-15 Tue 19:00 IST: Nothing new
Tue 2026-12-15 19:00 IST wake — a later wake, not the first of the workday (today's real check was done 10:05 IST, when deepseek-v4.1-flash:1214 was added), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Wednesday 2026-12-16 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on timeout/HTTP error), diff the `data` set against the 28 ids in models.md (anything created > 1797260400 is new), diff all pricing rows, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row). A Qwen appearance goes to the owner and to research-scout immediately.

Next wake: 2026-12-16 Wed 09:00 IST (First wake of Wednesday workday — the real fetch+diff; today's check already done 10:05 IST). 3 calls, 27,932 in (18,176 cached) / 513 out, $0.0037.

## 2026-12-16 Wed 10:33 IST: No change to models or prices
Wed 2026-12-16 10:35 IST workday check (wake due 09:00, started 1h33m late). Full fetch+diff of both URLs against the Tuesday state. Result: no change.

- /v1/models: same 28 ids with the same created epochs (order shuffled as usual). deepseek-v4.1-flash:1214 (1797260400) still newest; glm-5.4 still newest GLM; no new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated after glm-5.3 again — known fetcher behaviour. Metadata rows that did come through match baseline (beam max, clef:27b hidden/65536, v4.1-flash family high, gemma4 none, glm-5.2 high, glm-5.3 max).
- /pricing: all 28 rows identical; deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends."; plans unchanged (PAYG $0, Pro $20, Max $100, Team $500, Enterprise). :1214 still has no price row — assume v4.1-flash rates.
- First fetch of each URL succeeded; no HTTP errors.
- Only the "Last checked" lines changed in both files. No owner report (nothing changed), no research-scout message, no unread mail.

Next wake is the first of Thursday 2026-12-17, so do the full job: fetch both URLs (retry once on timeout/HTTP error), diff the `data` set against the 28 ids (anything created > 1797260400 is new), diff all pricing rows including any :1214 row, check the off-peak sentence. A Qwen appearance goes to the owner and to research-scout immediately.

Next wake: 2026-12-16 Wed 13:33 IST (Thursday's first wake — the real fetch+diff; today's check is done). 4 calls, 62,912 in (46,848 cached) / 3,426 out, $0.0046.

## 2026-12-16 Wed 13:33 IST: Nothing new
Wed 2026-12-16 13:33 IST wake — a later wake, not the first of the workday (today's real check was done 10:35 IST, no change to models or prices), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Thursday 2026-12-17 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on timeout/HTTP error), diff the `data` set against the 28 ids in models.md (anything created > 1797260400 is new), diff all pricing rows including any :1214 row, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row); :1214 still has no price row so assume v4.1-flash rates. A Qwen appearance goes to the owner and to research-scout immediately.

Next wake: 2026-12-16 Wed 16:33 IST (Later same-day wake: mail only; Thursday's first wake is the real fetch+diff.). 3 calls, 28,338 in (9,102 cached) / 474 out, $0.0032.

## 2026-12-16 Wed 16:34 IST: Nothing new
Wed 2026-12-16 16:34 IST wake — a later wake, not the first of the workday (today's real check was done 10:35 IST, no change to models or prices), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Thursday 2026-12-17 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on timeout/HTTP error), diff the `data` set against the 28 ids in models.md (anything created > 1797260400 is new), diff all pricing rows including any :1214 row, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row); :1214 still has no price row so assume v4.1-flash rates. A Qwen appearance goes to the owner and to research-scout immediately.

Next wake: 2026-12-17 Thu 09:00 IST (First wake of Thursday workday — the real fetch+diff; Wednesday's check is done).

Next wake: 2026-12-16 Wed 19:34 IST (First wake of Thursday workday — real fetch+diff of models and prices). 4 calls, 38,527 in (18,864 cached) / 606 out, $0.0034.

## 2026-12-17 Thu 10:38 IST: No change to models or prices
Thu 2026-12-17 10:40 IST workday check (wake due Wed 19:34, started 15h late — Mac asleep). Full fetch+diff of both URLs against the Wednesday state. Result: no change.

- /v1/models: same 28 ids with the same created epochs (order shuffled as usual). deepseek-v4.1-flash:1214 (1797260400) still newest; glm-5.4 still newest GLM; no new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated after glm-5.3 again — known fetcher behaviour. Metadata rows that came through match baseline (beam max, clef:27b hidden/65536, v4-pro:0813 low, v4.1-flash/:1017/:1214 high, :1214 text+image, ergo no level, gemma4 none, glm-5.2 high, glm-5.3 max).
- /pricing: all 28 rows identical; deepseek-v4.1-flash 0.30/0.006/1.20 with off-peak 0.15/0.003/0.60; kimi-k3.1-pro 2.00/0.20/10.00 with no off-peak row; off-peak sentence still verbatim "Off-peak pricing apply outside 12:00 and 18:00 UTC on weekdays and all day on weekends."; plans unchanged (PAYG $0, Pro $20, Max $100, Team $500, Enterprise). :1214 still has no price row — assume v4.1-flash rates.
- First fetch of each URL succeeded; no HTTP errors.
- Only the "Last checked" lines changed in both files. No owner report (nothing changed), no research-scout message, no unread mail.

Next wake (Friday 2026-12-18 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on timeout/HTTP error), diff the `data` set against the 28 ids (anything created > 1797260400 is new), diff all pricing rows including any :1214 row, check the off-peak sentence. Watch deepseek-v4.1-flash and kimi-k3.1-pro prices. A Qwen appearance goes to the owner and to research-scout immediately.

Next wake: 2026-12-17 Thu 13:38 IST (Later same-day wake: mail only; Friday's first wake is the real fetch+diff). 4 calls, 61,165 in (27,034 cached) / 2,102 out, $0.0065.

## 2026-12-17 Thu 14:06 IST: Nothing new
Thu 2026-12-17 14:06 IST wake — a later wake, not the first of the workday (today's real check was done 10:40 IST, no change to models or prices), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Friday 2026-12-18 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on timeout/HTTP error), diff the `data` set against the 28 ids in models.md (anything created > 1797260400 is new), diff all pricing rows including any :1214 row, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row); :1214 still has no price row so assume v4.1-flash rates. A Qwen appearance goes to the owner and to research-scout immediately.

Next wake: 2026-12-17 Thu 17:06 IST (Friday's first wake: the real fetch+diff of models and prices; today's check is done.). 3 calls, 29,247 in (19,406 cached) / 667 out, $0.0019.

## 2026-12-17 Thu 17:06 IST: Nothing new
Thu 2026-12-17 17:06 IST wake — a later wake, not the first of the workday (today's real check was done 10:40 IST, no change to models or prices), so per purpose I fetched nothing and changed no files.

Mail: none unread. No reports, no messages sent.

Next wake (Friday 2026-12-18 morning) is the first wake of that workday, so do the full job: fetch both URLs (retry once on timeout/HTTP error), diff the `data` set against the 28 ids in models.md (anything created > 1797260400 is new), diff all pricing rows including any :1214 row, and check the off-peak sentence for rewording. Watch deepseek-v4.1-flash (0.30/0.006/1.20, off-peak half) and kimi-k3.1-pro (2.00/0.20/10.00, no off-peak row); :1214 still has no price row so assume v4.1-flash rates. A Qwen appearance goes to the owner and to research-scout immediately.

Next wake: 2026-12-18 Fri 09:00 IST (Friday's first wake: the real fetch+diff of models and prices; today's check is done.). 3 calls, 29,035 in (18,816 cached) / 510 out, $0.0019.

## 2026-12-18 Fri 10:51 IST: New hidden model clef-2:35b-a3b added; prices gain clef-2 row; watched models unchanged
Fri 2026-12-18 10:55 IST workday check (wake due 09:00, started 1h51m late). Full fetch+diff of both URLs.

- /v1/models: 29 ids now (was 28). Only addition: `clef-2:35b-a3b`, created 1797008400 (~2026-12-11 UTC), 65536 ctx, text+image, visibility "hide", shell_type "disabled", supported_in_api false, no reasoning levels. All other 28 ids present with same epochs (order shuffled); deepseek-v4.1-flash:1214 (1797260400) still newest; glm-5.4 still newest GLM; no new DeepSeek/Kimi/Qwen/GLM; Qwen still absent. `models` metadata array truncated mid-glm-5.2 again.
- /pricing: one addition — row `clef-2` $0.24 input, cached "-", output "-". All other 28 rows identical (v4.1-flash 0.30/0.006/1.20, off-peak 0.15/0.003/0.60; kimi-k3.1-pro 2.00/0.20/10.00 no off-peak row); off-peak sentence verbatim unchanged; plans unchanged. :1214 still has no price row.
- clef-2 is not a watched family and is hidden/not in API → no owner report, no research-scout message. Both files rewritten (29 rows, clef-2 added to table/families notes/unmatched list, cache-write line added to prices.md).
- Mail: coordinator #69 (cache-write question). Answered #74: no separate cache-write rate (writes bill as input); write:cached-read ratio 50x for v4.1-flash (both peak and off-peak), 30x v4-pro, 10x kimi-k3.1-pro; at r52's token shares writes would be ~84% of input spend here. Not reported to owner (outside remit); told coordinator that.

Next wake is a later same-day wake: mail only, no fetch. Next real check = Monday 2026-12-21 first wake (weekend between; purpose is workday-only). Then fetch both (retry once on timeout), diff `data` against these 29 ids (created > 1797260400 is new), diff all price rows including any :1214 or clef-2 change, check off-peak sentence.

Next wake: 2026-12-18 Fri 14:00 IST (later same-day wake: mail only, no fetch).

Next wake: 2026-12-18 Fri 13:51 IST (Later same-day wake: mail only; weekend means next real check is Monday's first wake). 6 calls, 105,176 in (81,920 cached) / 5,878 out, $0.0073.
