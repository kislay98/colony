# Standing notes

Purpose: daily (workday) check of Ollama Cloud models + prices.

Files (both in workspace, overwrite in place):
- models.md — 27 model IDs from /v1/models `data` array + watched-family summary + partial metadata
- prices.md — per-1M-token table, off-peak rule, plan tiers

Baseline date: 2026-12-07. Watch list: new DeepSeek / Kimi / Qwen / GLM model; any price change to deepseek-v4.1-flash or kimi-k3.1-pro; any change to off-peak hours.

Gotchas:
- Diff on the `data` array of /v1/models. The bigger `models` metadata array gets truncated by the fetcher — don't rely on it for the list.
- Prices page rows sometimes lack a matching model id (dated tags like :1017, gemma4:31b vs "gemma4", clef:27b vs "clef"). Note these rather than flagging as changes.
- Qwen was absent in the baseline; an appearance would be reportable.
- Off-peak sentence grammar is odd ("outside 12:00 and 18:00 UTC on weekdays"); peak read as 12:00–18:00 UTC weekdays = 17:30–23:30 IST. Only deepseek-v4.1-flash and deepseek-v4-pro have off-peak rows (50% of peak); kimi-k3.1-pro has none.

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
