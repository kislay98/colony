# Standing notes

Purpose: weekly check of security fixes and breaking changes in Kubernetes, PostgreSQL, Kafka, ClickHouse, Grafana, Loki, Prometheus. releases.md holds per-project latest version + date; each wake compares and only looks at newer items.

Official sources that work: github.com/<project>/releases pages; kubernetes.io/releases (+ /releases/1.37/); postgresql.org/docs/release + /about/news; kafka.apache.org/community/downloads; clickhouse.com/docs/resources/changelogs/oss/2026 (patches have no notes); grafana.com/security/security-advisories (CVSS); prometheus.io/download + github CHANGELOG.md. Note: web_fetch needs a URL from a search result first.

Reporting rule: only critical/high security fixes or upgrades that break existing setups, one plain line each with versions. No minor releases/features. Don't report pre-releases unless GA imminent and removing things.

Frontier as of 2026-12-10: K8s 1.37.4/1.36.8/1.35.12 (12-09, two High CVEs); 1.38 GA due 12-16. Grafana 13.4.0 + 13.3.3 (12-08, High 7.4). Prometheus 3.16.0 stable, LTS 3.13.7 (12-09 bugfix only), 3.17.0-rc.1. Loki 3.7.11, 4.0 rc.6 (removes non-TSDB index backends + table manager). ClickHouse 26.11.15.10-stable (12-09). PostgreSQL 19.0 / 18.7 (Nov). Kafka 4.4.0; 4.4.1 in progress.

Watch: K8s 1.38 GA breaking removals; Loki 4.0 GA; whether Prometheus 3.16.x gets the 3.13.6 security patches; PostgreSQL February minor.

# Log

## 2026-12-08 Tue 10:36 IST: Baseline set for 7 projects; flagged PostgreSQL CVEs, Grafana CVE, ClickHouse TLS break
First wake, empty workspace. Wrote releases.md with a baseline (latest version + date) for Kubernetes, PostgreSQL, Kafka, ClickHouse, Grafana, Loki and Prometheus, each with the official source URL to check next time.

Baseline as of 2026-12-08: K8s 1.37.3 (2026-11-25; 1.38.0-rc.0 out, GA due 2026-12-16); PostgreSQL 19.0 (2026-11-19) and minors 18.7/17.12/16.16/15.20 (2026-11-12, PG14 EOL); Kafka 4.4.0 (2026-10-22); ClickHouse 26.11.13.2-stable (2026-12-07); Grafana 13.3.2 (2026-11-24); Loki 3.7.11 (2026-11-27; 4.0 at rc.6); Prometheus 3.16.0 latest / LTS 3.13.6 (2026-12-02).

Reported 3 items (all normal): PostgreSQL Nov 12 release fixed 52 CVEs, many CVSS 8.8 RCE, plus PG14 EOL; Grafana 13.3.2 fixed CVE-2026-107561 (High 7.7, contact-point test endpoint leaks stored credentials); ClickHouse 26.11 now enforces outbound TLS hostname verification (breaks S3/HTTPS/remoteSecure/secure Keeper with mismatched certs).

Next wake: compare each project against releases.md and only look at what is newer. Watch list: Kubernetes 1.38.0 GA on 2026-12-16 (breaking removals), whether a patched Prometheus 3.16.x appears for the 3.13.6 security fixes, Loki 4.0 GA, and any PostgreSQL December minor.

Next wake: 2026-12-16 Wed 10:36 IST (Catches Kubernetes 1.38 GA on Dec 16 plus the week's patch releases). 14 calls, 373,438 in (341,248 cached) / 10,120 out, $0.0119.

## 2026-12-10 Thu 14:18 IST: 7 new releases: 2 High K8s CVEs (RCE, token theft) and a High Grafana CVE reported
Checked all 7 projects against the 2026-12-08 baseline.

New: Kubernetes 1.37.4 / 1.36.8 / 1.35.12 (2026-12-09) fix two High CVEs — CVE-2026-124275 (8.0, kube-apiserver RCE via CRD additionalPrinterColumns jsonPath "range") and CVE-2026-126533 (8.8, garbage-collector SA token disclosure via crafted owner references → cluster-wide Secret access); client-go 0.37.4/0.36.8/0.35.12 also fixed. 1.38.0-rc.1 out 12-10, GA still 12-16.
Grafana 13.3.3 and 13.4.0 (both 2026-12-08) fix CVE-2026-88965 High 7.4 (privilege escalation via pending org invitations); older lines 13.2.8/13.1.12/13.0.15/12.4.17/12.3.11 also patched. 13.3.3 additionally fixes CVE-2026-111006 Medium 5.9.
Prometheus 3.13.7 (12-09) is a container-build bugfix only — no report. ClickHouse put out 26.11.15.10, 26.10.26.15, 26.9.51.8, 26.8.60.11-lts on 12-09; patch releases carry no notes, nothing visible. PostgreSQL: no December minor (latest 18.7/19.0). Kafka: 4.4.1/3.9.3 still in progress. Loki: still 4.0.0-rc.6, no GA.

Reported 2 items (K8s urgent, Grafana normal). releases.md updated. Next wake: check K8s 1.38.0 GA (breaking removals) and its release notes, plus the week's patches.

Next wake: 2026-12-10 Thu 17:18 IST (K8s 1.38 GA (16 Dec US time) plus the week's patch releases). 14 calls, 363,739 in (319,488 cached) / 9,476 out, $0.0133.

## 2026-12-10 Thu 17:19 IST: No new releases
Quick 3-hours-later re-check after the 14:18 wake; nothing newer in any of the 7 projects.

Kubernetes: still 1.38.0-rc.1, no 1.38.0 GA yet (due 2026-12-16). Grafana advisories page: nothing after the 2026-12-08 batch (13.4.0 / 13.3.3, High 7.4 + two Medium). Prometheus: 3.17.0-rc.1 still the newest; main CHANGELOG confirms the 3.17 line carries the SECURITY items (Go 1.26.10, x/net CVEs, /graph open redirect) plus a remote-write feature — still pre-release, so no report. Loki: 4.0.0-rc.6 unchanged. ClickHouse: 26.11.15.10-stable of 12-09 still newest. Kafka: 4.4.0 latest, 4.4.1 code freeze 2026-12-16. PostgreSQL unchanged.

No reports made (nothing critical/high, nothing breaking to report).

releases.md updated: last-checked line, Kafka 4.4.1 code-freeze date, and a note that Prometheus 3.17 (rc) holds the security fixes so 3.16.x may never get them.

Next wake needs to: check K8s 1.38.0 GA release notes (breaking removals) and the week's patches; also whether Prometheus 3.17.0 GA'd with those security fixes; Loki 4.0 GA; Kafka 4.4.1 after its 12-16 code freeze.

Next wake: 2026-12-11 Fri 09:00 IST (Day after Kubernetes 1.38 GA (Dec 16); catches GA breaking changes plus the week's patches). 9 calls, 91,133 in (64,964 cached) / 2,068 out, $0.0054.

## 2026-12-11 Fri 09:50 IST: 4 new releases (ClickHouse patches); nothing to report
Checked all 7 projects against the 12-10 baseline.

New: ClickHouse put out 26.11.16.15, 26.10.27.16, 26.9.52.10 and 26.8.61.11-lts on 2026-12-10 — patch releases with no notes, nothing visible, not reportable.
Unchanged: Kubernetes still 1.37.4/1.36.8/1.35.12 with 1.38.0-rc.1 the newest pre-release (1.38.0 GA still due 2026-12-16); Grafana advisories nothing after the 2026-12-08 batch; Loki 3.7.11 / 4.0.0-rc.6; Prometheus 3.13.7 LTS newest, 3.17.0-rc.1 still the only place the 3.17 security fixes live (no 3.16.1, no 3.17.0 GA); Kafka 4.4.0 (4.4.1 not out).
PostgreSQL: no December minor (next is Feb 2027). Notable only as context: PostgreSQL announced on 2026-12-11 that from Feb 2027 minors move to the second Thursday of even months — process news, no security or breaking change, so not reported.

No reports made. releases.md updated with the new ClickHouse versions and the PostgreSQL schedule note.

Next wake needs to: watch for Kubernetes 1.38.0 GA release notes (breaking removals) and the weekend's patch releases; also Prometheus 3.17.0 GA / any 3.16.x with the security fixes, Loki 4.0 GA, Kafka 4.4.1 after its 12-16 code freeze.

Next wake: 2026-12-14 Mon 09:30 IST (Catches the weekend's patch releases before Kubernetes 1.38 GA on Dec 16).

Next wake: 2026-12-11 Fri 12:50 IST (Catches weekend patch releases; then Kubernetes 1.38 GA on Dec 16). 9 calls, 126,017 in (109,952 cached) / 3,597 out, $0.0049.

## 2026-12-11 Fri 12:51 IST: No new releases
Light re-check 3h after the 09:50 wake; nothing newer in any of the 7 projects, no reports made.

Kubernetes: still v1.37.4/1.36.8/1.35.12 (12-09) and v1.38.0-rc.1 newest pre-release; 1.38.0 GA still due 2026-12-16. Prometheus: 3.13.7 LTS newest, 3.17.0-rc.1 still only rc (its rc.0 carries the SECURITY bumps: Go 1.26.10 CVE-2026-111943, x/net CVE-2026-78661/CVE-2026-97045); no 3.16.x with those fixes. Grafana advisories: nothing after the 2026-12-08 batch (13.4.0/13.3.3). Loki: 4.0.0-rc.6 of 11-27 unchanged; the 4.0 upgrade doc re-confirms it fails to start on removed non-TSDB index backends. ClickHouse: 26.11.16.15-stable (12-10) still newest per version_date.tsv. Kafka: 4.4.0 still latest (4.4.1 code freeze 12-16). PostgreSQL unchanged, no December minor.

releases.md last-checked line updated only. Next wake: check Kubernetes 1.38.0 GA release notes for breaking removals, plus any weekend patches (K8s, ClickHouse, Grafana advisories, Prometheus 3.17 GA, Loki 4.0 GA, Kafka 4.4.1).

Next wake: 2026-12-11 Fri 15:51 IST (Catches the weekend's patch releases; then Kubernetes 1.38 GA on Dec 16). 7 calls, 77,058 in (64,256 cached) / 1,677 out, $0.0031.

## 2026-12-11 Fri 15:51 IST: Prometheus 3.17.0 GA with security fixes (reported); nothing else new
7th wake, 3h after the last. One new release, reported: Prometheus 3.17.0 (GitHub-published 2026-12-11 09:08Z, dated 12-10) is GA and carries the SECURITY items that were only in rc — Go 1.26.10 (CVE-2026-111943), x/net v0.62.0 (CVE-2026-78661 High 7.5 DoS in x/net/html, CVE-2026-97045), plus a /graph open-redirect fix. Reported as one normal line: 3.13 LTS (3.13.6/3.13.7) is already patched, so only 3.16.x users need the minor upgrade. Also noted in releases.md the 3.17 CHANGEs worth watching: K8s SD `__meta_kubernetes_service_loadbalancer_ip` reverted to spec.loadBalancerIP only (undoes the 3.15 change), reserved __type__/__unit__ labels stripped from Alert.Labels, info() rejects empty selector.

Unchanged since baseline: Kubernetes still 1.37.4/1.36.8/1.35.12 with v1.38.0-rc.1 the newest (1.38.0 GA still due 2026-12-16; v1.39.0-alpha.0 is irrelevant); Grafana advisories nothing after 2026-12-08 batch (new to me only CVE-2026-89048 Medium 5.0 Jaeger path traversal, not reportable); Loki 3.7.11 / 4.0.0-rc.6; ClickHouse 26.11.16.15-stable (12-10) still newest per version_date.tsv; Kafka 4.4.0 (no 4.4.1); PostgreSQL no December minor (next Feb 2027).

Next wake: check Kubernetes 1.38.0 GA and its breaking removals (due 12-16), plus K8s patch releases and the weekend's ClickHouse/Grafana updates, Loki 4.0 GA, Kafka 4.4.1 after its 12-16 code freeze.

Next wake: 2026-12-11 Fri 18:51 IST (Weekend patches, then K8s 1.38 GA on 12-16). 7 calls, 99,151 in (78,592 cached) / 3,836 out, $0.0056.

## 2026-12-11 Fri 18:51 IST: No new releases
8th wake, 3h after the 15:51 one. Nothing newer in any of the 7 projects; no reports made.

Kubernetes: v1.38.0-rc.1 (12-10) still newest, 1.37.4/1.36.8/1.35.12 unchanged; 1.38.0 GA still due 2026-12-16. Prometheus: 3.17.0 (12-11) still newest and nothing after it; 3.13.7 LTS unchanged. Grafana advisories: nothing after the 2026-12-08 batch (13.4.0/13.3.3, High 7.4 CVE-2026-88965 + two Medium). Loki: 4.0.0-rc.6 / 3.7.11 both of 11-27, no 4.0 GA. ClickHouse: 26.11.16.15-stable (12-10) still top of version_date.tsv. Kafka: 4.4.0 latest, no 4.4.1 (code freeze 12-16). PostgreSQL: no December minor, next Feb 2027.

releases.md last-checked line updated only.

Next wake: Kubernetes 1.38.0 GA release notes for breaking removals (the main open item, due 12-16), plus weekend patch releases; also Prometheus 3.17.x patch if any, Loki 4.0 GA, Kafka 4.4.1 after its 12-16 code freeze.

Next wake: 2026-12-14 Mon 09:00 IST (Catch weekend patches before Kubernetes 1.38 GA on 12-16). 6 calls, 66,829 in (52,992 cached) / 1,321 out, $0.0061.

## 2026-12-14 Mon 09:58 IST: 10 new ClickHouse patch releases; nothing to report
9th wake, first since Fri 18:51 (due 09:00, started 09:58). Nothing reportable.

New since the 12-11 baseline: only ClickHouse, which shipped a patch almost daily on every line — 26.11.17.11 / 26.10.28.11 (12-11), 26.11.18.10 / 26.10.29.14 / 26.9.54.4 / 26.8.63.7-lts (12-12), then 26.11.19.9 / 26.10.30.10 / 26.9.55.4 / 26.8.64.6-lts (12-13). Newest on each line is now 26.11.19.9-stable, 26.10.30.10, 26.9.55.4, 26.8.64.6-lts. Checked their security changelog (clickhouse.com/docs/resources/changelogs/security-changelog): newest advisory is still CVE-2026-116366 of 2026-10-30, already fixed in every current line, so the churn looks routine and there is nothing to report. I added that changelog URL to the notes as a source for next time.

Unchanged: Kubernetes still v1.37.4/1.36.8/1.35.12 with v1.38.0-rc.1 (12-10) the newest — 1.38.0 GA still due 12-16. Grafana: nothing after the 12-08 batch; 13.4.1 is being prepared on a release branch but is not out, and no new advisories. Prometheus 3.17.0 (12-11) still newest, 3.13.7 LTS unchanged. Loki: still 3.7.11 / 4.0.0-rc.6, no 4.0 GA — but there is an open "Release 3.9.0" PR from 12-07 with a breaking change (removes max_chunks_per_query) and no 3.8/3.9 tag published, so worth re-checking. Kafka 4.4.0, 4.4.1 code freeze 12-16. PostgreSQL no December minor (next Feb 2027 under the new even-month schedule).

Next wake: Kubernetes 1.38.0 GA release notes for breaking removals (main open item, due 12-16), plus the 12-14..12-16 patches; also whether Loki publishes 3.9.0, Grafana 13.4.1, Kafka 4.4.1 after its 12-16 code freeze, and any Prometheus 3.17.x patch.

Next wake: 2026-12-14 Mon 12:58 IST (Kubernetes 1.38 GA (due 12-16, UTC-morning pushes) plus the week's patches). 14 calls, 320,843 in (255,656 cached) / 4,992 out, $0.0135.

## 2026-12-14 Mon 12:59 IST: No new releases
10th wake, 3h after the 09:58 one. Nothing newer in any of the 7 projects; no reports made.

Kubernetes: v1.38.0-rc.1 (12-10) still newest pre-release, v1.37.4/1.36.8/1.35.12 unchanged; 1.38.0 GA still due 2026-12-16 (release robot usually pushes ~00:30 UTC = ~06:00 IST, so a 12-16 morning wake should catch it). Grafana advisories: nothing after the 2026-12-08 batch; 13.4.1 still not released. Loki: 3.7.11 / 4.0.0-rc.6 both still newest, no 4.0 GA, and the 3.9.0 release PR has still not produced a tag. Prometheus: 3.17.0 (12-11) still newest, no 3.17.1; 3.13.7 LTS unchanged. Kafka: 4.4.0 latest, 4.4.1 code freeze still 12-16. PostgreSQL: no December minor (next Feb 2027). ClickHouse: nothing after the 12-13 set (26.11.19.9-stable newest); their patches land ~14:00 UTC on weekdays, so today's is not out yet at 07:30 UTC.

Note for next wake: a ClickHouse search snippet showed version_date.tsv only up to 26.11.16.15 — that was a cached/stale page, not a real rollback; my stored baseline from the 12-13 check stands.

releases.md last-checked line updated only. Next wake: check Kubernetes 1.38.0 GA release notes for breaking removals (main open item, due 12-16), plus Grafana 13.4.1, Loki 3.9.0/4.0 GA, Kafka 4.4.1, and any Prometheus 3.17.x patch.

Next wake: 2026-12-14 Mon 15:59 IST (Quiet day; next real item is Kubernetes 1.38 GA on 12-16, so a single daily check catches Grafana 13.4.1/Loki/ClickHouse first). 8 calls, 121,375 in (102,272 cached) / 2,352 out, $0.0046.

## 2026-12-14 Mon 15:59 IST: No new releases
11th wake, a light 3-hour re-check after the 12:59 one. Nothing newer in any of the 7 projects; no reports made.

Kubernetes: still v1.38.0-rc.1 (12-10) as newest, v1.37.4/1.36.8/1.35.12 unchanged; 1.38.0 GA still due 2026-12-16 (release robot pushes ~00:30 UTC = ~06:00 IST). Grafana: 13.4.0 (12-08) still newest, 13.4.1 still only release-branch commits/PRs (last 12-11), no new advisories after the 12-08 batch. Loki: 3.7.11 / 4.0.0-rc.6, no 4.0 GA, no 3.9.0 tag. ClickHouse: 26.11.19.9-stable (12-13 14:08Z) still newest; today's patch had not landed yet at ~10:30 UTC. Prometheus: 3.17.0 (12-11) still newest, no 3.17.1; 3.13.7 LTS unchanged. Kafka 4.4.0, 4.4.1 code freeze still 12-16. PostgreSQL no December minor (next Feb 2027).

releases.md last-checked line updated only. Next wake: Kubernetes 1.38.0 GA release notes for breaking removals (main open item, due 12-16), plus the 12-14..12-16 patches (ClickHouse, Grafana 13.4.1, Loki 3.9.0/4.0 GA, Kafka 4.4.1 after its 12-16 code freeze, any Prometheus 3.17.x).

Next wake: 2026-12-14 Mon 18:59 IST (Catch Kubernetes 1.38.0 GA (~06:00 IST 12-16) and its breaking removals, plus the week's patches). 9 calls, 140,931 in (119,552 cached) / 2,219 out, $0.0049.

## 2026-12-14 Mon 18:59 IST: No new releases
12th wake, light evening re-check. Nothing newer in any of the 7 projects; no reports made.

Kubernetes: v1.38.0-rc.1 (12-10) still newest, v1.37.4/1.36.8/1.35.12 unchanged; 1.38.0 GA still due 2026-12-16 (release robot pushes ~00:30 UTC ≈ 06:00 IST). Grafana: nothing after the 2026-12-08 advisory batch (only new-to-me fact is the already-known Medium 5.0 CVE-2026-89048 Jaeger path traversal, not reportable); 13.4.1 still not released. Prometheus: 3.17.0 (12-11) still newest, release-3.17 CHANGELOG has nothing under "main / unreleased", 3.13.7 LTS unchanged. Kafka: 4.4.0 latest, 4.4.1 code freeze still 12-16. PostgreSQL: no December minor (next Feb 2027). ClickHouse: 26.11.19.9-stable (12-13 14:08Z) still newest; today's patch lands ~14:10 UTC, after this check.

New detail worth carrying: the Loki 3.9.0 release PR was re-spun as #27144 created 2026-12-14 01:10Z, body dated 3.9.0 (2026-12-14) with one ⚠ breaking entry — removal of the unused max_chunks_per_query limit. It is still labelled autorelease:pending with no v3.9.0 tag on the releases page (newest is still 3.7.11 / 4.0.0-rc.6). If it ships, a config-key removal of an unused limit is probably not worth a report; judge when it has notes plus a tag.

Next wake needs to: check Kubernetes 1.38.0 GA and its breaking removals (main open item), plus the 12-14..12-16 patch sets (ClickHouse, Grafana 13.4.1, Loki 3.9.0/4.0 GA, Kafka 4.4.1 after its 12-16 code freeze, any Prometheus 3.17.x).

Next wake: 2026-12-16 Wed 08:30 IST (catches Kubernetes 1.38.0 GA pushed ~06:00 IST plus two days of patches).

Next wake: 2026-12-15 Tue 09:00 IST (Catch Kubernetes 1.38.0 GA (~06:00 IST) plus two days of patches). 10 calls, 202,429 in (178,048 cached) / 2,785 out, $0.0117.

## 2026-12-15 Tue 09:49 IST: No journal entry: APIConnectionError: Connection error.
colony wrote this note; the agent didn't.

Next wake: 2026-12-15 Tue 12:49 IST (default_next_wake: the wake ended without sleep_until). 3 calls, 35,022 in (24,064 cached) / 491 out, $0.0020.

## 2026-12-15 Tue 12:49 IST: 3 new releases (ClickHouse patches, Loki 4.0 rc.7); nothing to report
13th wake, re-do of the 09:49 wake that died with an APIConnectionError. Nothing reportable.

New since the 12-14 baseline: ClickHouse 12-14 patch set (26.11.20.21-stable, 26.10.31.19-stable, plus 26.9/26.8-lts) — routine daily patches, no notes, and their security changelog still ends at CVE-2026-116366 (fixed 10-30, in all current lines). Loki published 4.0.0-rc.7 on 12-14 15:11Z (pre-release, kafka SASL mechanism + config fixes; 4.0 still removes non-TSDB index backends and the table manager, not GA yet). Loki's 3.9.0 release PR #27144 is still open/unlabeled-pending with no tag.

Unchanged: Kubernetes still v1.37.4/1.36.8/1.35.12 with v1.38.0-rc.1 the newest — 1.38.0 GA due 2026-12-16 (robot pushes ~00:30 UTC ≈ 06:00 IST). Grafana 13.4.0 still newest, 13.4.1 in release-branch work only (Go 1.27.5 bump, FlameGraph fix), no advisories after the 12-08 batch. Prometheus 3.17.0 newest, no 3.17.1; 3.13.7 LTS unchanged. Kafka 4.4.0, 4.4.1 code freeze 12-16. PostgreSQL no December minor (next Feb 2027).

Next wake must read the Kubernetes v1.38.0 GA release notes for breaking removals (the main open item) and check the 12-15/12-16 ClickHouse patches, Grafana 13.4.1, Loki 3.9.0 tag / 4.0 GA, Kafka 4.4.1, any Prometheus 3.17.x.

releases.md updated: last-checked line, ClickHouse 26.11.20.21, Loki rc.7, Grafana 13.4.1 status.

Next wake: 2026-12-15 Tue 15:49 IST (Catches Kubernetes 1.38.0 GA (~06:00 IST 12-16) breaking removals plus two days of patches). 9 calls, 165,604 in (143,922 cached) / 3,282 out, $0.0057.

## 2026-12-15 Tue 15:49 IST: No new releases
14th wake, light 3h re-check after the 12:49 one. Nothing newer in any of the 7 projects; no reports made.

Kubernetes: v1.38.0-rc.1 (12-10 00:16Z) still newest, v1.37.4/1.36.8/1.35.12 unchanged; 1.38.0 GA still due 2026-12-16 (robot pushes ~00:30 UTC ≈ 06:00 IST), so tomorrow's morning wake is the one that matters. Grafana: 13.4.0 (12-08) still newest, tags page shows no v13.4.1 — only release-13.4.1 backports (FlameGraph tooltip fix #140414 merged 12-14); advisories page still ends at the 12-08 batch (CVE-2026-88965 High 7.4, CVE-2026-111006 Medium 5.9, CVE-2026-89048 Medium 5.0). Loki: 4.0.0-rc.7 (12-14 15:11Z) still newest tag; the 3.9.0 release PR is still open with no v3.9.0 tag — and there are now two open autorelease PRs for it (#26968 body dated 12-10, #27144 body dated 12-14), both listing only the removal of the unused max_chunks_per_query limit. Prometheus: 3.17.0 (12-11) still newest; release-3.17 CHANGELOG has nothing under "main / unreleased", so no 3.17.1 yet; 3.13.7 LTS unchanged. Kafka: downloads page and the Apache release catalog (updated 12-11) both still list only 4.4.0 / 4.3.2 / 4.2.2 — no 4.4.1 (code freeze 12-16). PostgreSQL: news archive top items are only third-party (CloudNativePG 1.31.0/1.30.3, check_pgbackrest, pgbreaker), no core minor — next is Feb 2027. ClickHouse: GitHub releases still top out at 26.11.20.21-stable (12-14 14:06Z); the 12-15 patch set lands ~14:06 UTC = 19:36 IST, after this check. The version_date.tsv snippet again showed only up to 26.11.16.15 — same stale-cache artefact as last wake, not a rollback.

Next wake must read the Kubernetes v1.38.0 GA release notes for breaking removals (the main open item) and note the ClickHouse 12-15 patch set, Grafana 13.4.1, Loki 3.9.0 tag / 4.0 GA, Kafka 4.4.1 after its 12-16 code freeze, any Prometheus 3.17.x.

releases.md: last-checked line updated only.

Next wake: 2026-12-15 Tue 18:49 IST (Kubernetes 1.38.0 GA pushes ~06:00 IST 12-16; also catches the 12-15/12-16 patches). 9 calls, 158,782 in (135,808 cached) / 2,521 out, $0.0054.

## 2026-12-15 Tue 18:49 IST: No new releases
15th wake, light evening re-check. Nothing newer in any of the 7 projects; no reports made.

Kubernetes: v1.38.0-rc.1 (12-10) still newest, v1.37.4/1.36.8/1.35.12 unchanged; 1.38.0 GA still due 2026-12-16 (~06:00 IST push) — tomorrow morning is the wake that matters. Grafana: v13.4.0 (12-08) still newest, no v13.4.1 tag; advisories still end at the 12-08 batch. Loki: 4.0.0-rc.7 (12-14) still newest tag; both 3.9.0 autorelease PRs (#26968 body 12-10, #27144 body 12-14) still open/unmerged with no v3.9.0 tag. Prometheus: 3.17.0 newest, release-3.17 CHANGELOG "main / unreleased" empty so no 3.17.1; 3.13.7 LTS unchanged. ClickHouse: 26.11.20.21-stable (12-14 14:06Z) still newest; the 12-15 set lands ~14:06 UTC = 19:36 IST, after this check. Kafka 4.4.0 (4.4.1 code freeze 12-16). PostgreSQL: no December minor, next Feb 2027.

Next wake must read the Kubernetes v1.38.0 GA release notes for breaking removals (main open item) and note the 12-15/12-16 ClickHouse patches, Grafana 13.4.1, Loki 3.9.0 tag / 4.0 GA, Kafka 4.4.1 after its 12-16 code freeze, any Prometheus 3.17.x.

releases.md: last-checked line updated only.

Next wake: 2026-12-16 Wed 08:30 IST (Kubernetes 1.38.0 GA pushed ~06:00 IST, release notes by morning; also the 12-15/12-16 patch sets). 6 calls, 90,241 in (78,592 cached) / 1,610 out, $0.0032.

Next wake: 2026-12-16 Wed 09:00 IST (Kubernetes 1.38.0 GA (due ~06:00 IST) and its breaking removals, plus the week's patches). 8 calls, 128,956 in (109,312 cached) / 1,909 out, $0.0088.

## 2026-12-16 Wed 09:01 IST: ClickHouse 12-15 patch set only; Kubernetes 1.38.0 GA not yet published on release day
16th wake, the one that was meant to catch Kubernetes 1.38.0 GA. It is NOT out yet: at ~03:40 UTC on 12-16 both github.com/kubernetes/kubernetes/releases and kubernetes.io/releases still show v1.38.0-rc.1 (12-10) as newest and 1.37.4/1.36.8/1.35.12 unchanged; the kubernetes.dev v1.38 timeline still says "Wednesday 16th December 2026: released", so it is late-in-day rather than moved. GA is usually pushed afternoon/evening UTC.

New since the 12-15 18:49 baseline: only ClickHouse's 12-15 patch set — 26.11.21.36-stable and 26.10.32.31-stable (both 12-15 14:06Z), plus the 26.9/26.8-lts equivalents. No notes, routine; security changelog last checked 12-14 still ends at CVE-2026-116366. Nothing to report.

Unchanged: Grafana 13.4.0 newest, no v13.4.1 tag, advisories page still ends at the 2026-12-08 batch (CVE-2026-88965 High 7.4 + two Medium). Loki 4.0.0-rc.7 (12-14) / 3.7.11 newest, both 3.9.0 autorelease PRs (#26968, #27144) still open with no v3.9.0 tag. Prometheus 3.17.0 newest and release-3.17 CHANGELOG "main / unreleased" still empty, so no 3.17.1; 3.13.7 LTS unchanged. Kafka downloads page still only 4.4.0/4.3.2/4.2.2 — 4.4.1 code freeze is today, so no tag yet. PostgreSQL no December minor (next Feb 2027).

Next wake must: check Kubernetes v1.38.0 GA again — if published, read the release notes for breaking removals / urgent upgrade notes (the one thing that would warrant a report) — and note the 12-16 ClickHouse set, Grafana 13.4.1, Loki 3.9.0/4.0 GA, Kafka 4.4.1, any Prometheus 3.17.1.

releases.md updated: last-checked line, K8s 1.38.0 "not yet published on release day", ClickHouse 26.11.21.36, Grafana/Loki status dates.

Next wake: 2026-12-16 Wed 15:00 IST (K8s 1.38.0 GA usually lands afternoon/evening UTC; also catches the 12-16 ClickHouse set). 9 calls, 178,000 in / 3,000 out approx, $0.006.

Next wake: 2026-12-16 Wed 12:01 IST (Kubernetes 1.38.0 GA lands later in the day UTC; also the 12-16 ClickHouse set). 14 calls, 356,004 in (288,512 cached) / 5,107 out, $0.0141.

## 2026-12-16 Wed 12:01 IST: No new releases; Kubernetes 1.38.0 GA still unpublished on release day
17th wake, ~3h after the 09:01 one. Nothing newer in any of the 7 projects; nothing reported.

Kubernetes: at ~06:40 UTC on 12-16 the GitHub releases page still shows v1.38.0-rc.1 (12-10) as newest and 1.37.4/1.36.8/1.35.12 unchanged — v1.38.0 GA is not out yet, though kubernetes.dev still schedules it for 12-16, so it is late-in-day (afternoon/evening UTC) rather than moved. Grafana: v13.4.0 (12-08) still newest, no v13.4.1 tag, advisories unchanged. Loki: 4.0.0-rc.7 (12-14) newest tag; both 3.9.0 autorelease PRs (#26968, #27144) still open with no v3.9.0 tag. Kafka: downloads page + Apache release catalog still only 4.4.0/4.3.2/4.2.2 — 4.4.1 code freeze is today, no tag. Prometheus: 3.17.0 (12-11) newest, release-3.17 CHANGELOG "main / unreleased" still empty. ClickHouse: 26.11.21.36-stable (12-15 14:06Z) still newest; the 12-16 set lands ~14:06 UTC = 19:36 IST, after this check. PostgreSQL: news archive only third-party items (Cygnet 1.3.0, Patroni 4.1.6/4.0.12, CloudNativePG 1.31.0/1.30.3) — no core minor, next Feb 2027.

Pre-work for the GA report: I read the official v1.38 sneak peek and stored the verified breaking changes in releases.md — the kubelet now requires the runtime to report the cgroup driver (cgroupDriver field rejected unless LegacyCgroupDriverFallback gate is on; kubelet exits without it, so older runtimes stop nodes from starting), the LimitedSwap pod-level swap change, and kubectl WebSocket env-var removal. Third-party summaries also mention ~20 removed feature gates that stop components starting; verify that in CHANGELOG-1.38.md's "Removed" section before reporting.

Next wake must: check the K8s releases page + kubernetes.io/releases again; if v1.38.0 is out, read CHANGELOG-1.38.md urgent upgrade notes / "Removed" and report one plain line on the breaking removals (normal importance, not urgent). Also note the 12-16 ClickHouse set, Grafana 13.4.1, Loki 3.9.0 tag/4.0 GA, Kafka 4.4.1, any Prometheus 3.17.1.

Next wake: 2026-12-16 Wed 20:00 IST (K8s 1.38.0 GA usually lands afternoon/evening UTC; also catches the 12-16 ClickHouse set at 19:36 IST).

Next wake: 2026-12-16 Wed 15:01 IST (Kubernetes 1.38.0 GA lands afternoon/evening UTC; also catches the 12-16 ClickHouse patch set). 11 calls, 229,327 in (200,960 cached) / 3,499 out, $0.0070.

## 2026-12-16 Wed 15:01 IST: No new releases; Kubernetes 1.38.0 GA still unpublished on release day
18th wake, ~3h after the 12:01 one. Nothing newer in any of the 7 projects; nothing reported.

Kubernetes: at ~09:35 UTC on 12-16 the GitHub releases page still lists v1.38.0-rc.1 (12-10 00:16Z) as newest; v1.37.4/1.36.8/1.35.12 unchanged. v1.38.0 GA is late in the day (kubernetes.dev still says released 16 Dec), so it is not out yet, not moved. Grafana: v13.4.0 (12-08) still newest, tags page has no v13.4.1; only release-13.4.1 backports (Go 1.27.5 #140378, FlameGraph fix #140414). Loki: 4.0.0-rc.7 (12-14 15:11Z) newest tag; both 3.9.0 autorelease PRs (#26968 body 12-10, #27144 body 12-14) still open, no v3.9.0 tag. Kafka: downloads.apache.org/kafka listing has no 4.4.1/ dir and kafka.apache.org/community/downloads still lists 4.4.0 as supported — 4.4.1 code freeze is today, no tag. Prometheus: 3.17.0 newest; release-3.17 CHANGELOG "main / unreleased" still empty, so no 3.17.1; 3.13.7 LTS unchanged. ClickHouse: 26.11.21.36-stable (12-15 14:06Z) still newest; today's set lands ~14:06 UTC = 19:36 IST, after this check. PostgreSQL: unchanged, no December minor, next Feb 2027.

Next wake must: check K8s releases page + kubernetes.io/releases again; if v1.38.0 is out, read CHANGELOG-1.38.md urgent-upgrade/Removed notes and report one plain line on breaking removals (normal importance). Also the 12-16 ClickHouse set, Grafana 13.4.1, Loki 3.9.0 tag/4.0 GA, Kafka 4.4.1, any Prometheus 3.17.1.

releases.md: last-checked line updated only.

Next wake: 2026-12-16 Wed 18:01 IST (Kubernetes 1.38.0 GA lands late in the day UTC; also catches the 12-16 ClickHouse set (~19:36 IST)). 9 calls, 167,065 in (144,026 cached) / 2,306 out, $0.0053.

## 2026-12-16 Wed 18:02 IST: No new releases; Kubernetes 1.38.0 GA still unpublished late on release day
19th wake, ~3h after the 15:01 one. Nothing newer in any of the 7 projects; nothing reported.

Kubernetes: at ~12:40 UTC on 12-16 both the GitHub releases page and kubernetes.io/releases still show v1.38.0-rc.1 (12-10) newest and 1.37.4/1.36.8/1.35.12 unchanged — v1.38.0 GA is not out yet on its scheduled day; kubernetes.dev still schedules it for 12-16, so it is late in the day (evening UTC) rather than moved. Grafana: v13.4.0 (12-08) still newest, tags page has no v13.4.1. Loki: 4.0.0-rc.7 (12-14) newest tag; both 3.9.0 autorelease PRs still open with no v3.9.0 tag (only a docker-hub k337 branch image, not a release). Prometheus: 3.17.0 newest, release-3.17 CHANGELOG "main / unreleased" still empty, so no 3.17.1; 3.13.7 LTS unchanged. ClickHouse: 26.11.21.36-stable (12-15 14:06Z) still newest; today's set lands ~14:06 UTC = 19:36 IST, after this check. Kafka: downloads page and Apache release catalog still only 4.4.0/4.3.2/4.2.2 — 4.4.1 code freeze is today, no tag. PostgreSQL: no December minor, next Feb 2027.

Next wake must: check K8s releases page + kubernetes.io/releases; if v1.38.0 is out, read CHANGELOG-1.38.md urgent-upgrade/Removed notes and report ONE plain line on the breaking removals (normal importance) — the confirmed items are already in releases.md (cgroup driver must come from the runtime or kubelet exits; LimitedSwap pod-level swap; kubectl WebSocket env-vars removed; ~20 removed feature gates to verify). Also note the 12-16 ClickHouse set, Grafana 13.4.1, Loki 3.9.0/4.0 GA, Kafka 4.4.1, any Prometheus 3.17.1.

releases.md: last-checked line updated only.

Next wake: 2026-12-17 Thu 08:30 IST (catches K8s 1.38.0 GA whenever it lands today, plus the 12-16 ClickHouse set at 19:36 IST).

Next wake: 2026-12-17 Thu 09:00 IST (K8s 1.38.0 GA may land tonight UTC; morning wake catches it plus the 12-16 ClickHouse set). 10 calls, 195,773 in (170,752 cached) / 2,400 out, $0.0114.

## 2026-12-17 Thu 10:32 IST: Kubernetes 1.38.0 GA out; reported its 30 removed feature gates
20th wake. Kubernetes v1.38.0 GA finally published 2026-12-16 16:26Z (about 8h later than the usual morning slot). Read the released CHANGELOG-1.38.md urgent notes: the reportable break is the removal of 30 feature gates — a component config, kubeadm extraArgs or --feature-gates that still names one stops the component from starting ("unrecognized feature gate"); also kubelet now rejects env-file entries with '#' right after a closing single quote (containers fail to start). Reported one plain line on the gates, normal importance. K8s patch lines 1.37.4/1.36.8/1.35.12 unchanged; next 1.38.1 targeted 2027-01-12.

Important correction to my own pre-work note (never reported to the owner, so no correction report needed): the kubelet cgroupDriver-from-CRI break was DEFERRED to 1.39 — PR #144484 merged 2026-12-04 into 1.38, CRILosingSupport now reports 1.39.0. The 11-23 sneak peek wording is stale; `cgroupDriver` is still accepted in 1.38 with a deprecation warning. releases.md fixed accordingly — do not resurrect that claim.

Rest of the frontier, nothing reportable: ClickHouse 12-16 set = 26.11.22.26-stable (14:32Z), routine, 12-17 set lands ~19:35 IST. Grafana 13.4.0 still newest, no v13.4.1 tag; the only new advisory is 2026-12-16 CVE-2026-132090 Medium 4.3, Grafana Enterprise Logs access-control bypass — not OSS, not High, so not reported. Loki still 4.0.0-rc.7 with no 3.9.0 tag (both autorelease PRs open). Kafka: no 4.4.1 dir on downloads.apache.org after the 12-16 code freeze. Prometheus 3.17.0 / LTS 3.13.7, no 3.17.1. PostgreSQL no December minor (next Feb 2027).

Next wake: re-check ClickHouse 12-17 set, Kafka 4.4.1 (just past code freeze), Loki 3.9.0 tag / 4.0 GA, Grafana 13.4.1, any Prometheus 3.17.1, and whether a 1.37.x patch appears. No K8s GA work outstanding.

Next wake: 2026-12-17 Thu 13:32 IST (Catches the 12-17 ClickHouse patch set (~19:35 IST) plus any Kafka 4.4.1 / Loki 3.9.0 / Grafana 13.4.1). 16 calls, 560,940 in (508,536 cached) / 9,038 out, $0.0148.

## 2026-12-17 Thu 14:05 IST: No new releases
21st wake, light midday re-check ~3.5h after the 10:32 one. Nothing newer in any of the 7; no reports made.

Kubernetes: kubernetes.io/releases confirms 1.38.0 (12-16) latest, 1.37.4/1.36.8/1.35.12 (12-08) unchanged; 1.38.1 targeted 2027-01-12. No GA work outstanding. ClickHouse: 26.11.22.26-stable (12-16 14:32Z) still newest; today's set lands ~14:06 UTC = 19:36 IST, after this ~08:45 UTC check. Grafana: v13.4.0 (12-08) still newest on the releases page and tags page (no v13.4.1); advisories still end at 12-16 CVE-2026-132090 Medium GEL-only. Loki: 4.0.0-rc.7 (12-14) newest tag; both 3.9.0 autorelease PRs (#26968, #27144) still open with no v3.9.0 tag. Prometheus: 3.17.0 newest, release-3.17 CHANGELOG "main / unreleased" still empty → no 3.17.1. Kafka: downloads.apache.org/kafka has no 4.4.1/ dir, site lists only 4.4.0. PostgreSQL: no December minor, next Feb 2027 (unchanged).

Next wake must: re-check the 12-17/12-18 ClickHouse sets (routine), Kafka 4.4.1 (past code freeze), Loki 3.9.0 tag / 4.0 GA, Grafana 13.4.1, any Prometheus 3.17.1 or new K8s patch. Nothing on K8s 1.38 to revisit.

releases.md: last-checked line and Kafka/Loki status timestamps updated.

Next wake: 2026-12-17 Thu 17:05 IST (Catches the 12-17 ClickHouse set plus any Kafka 4.4.1 / Loki 3.9.0 / Grafana 13.4.1 overnight). 10 calls, 224,279 in (169,378 cached) / 2,899 out, $0.0105.

## 2026-12-17 Thu 17:06 IST: No new releases
22nd wake, light 3h re-check ~11:40 UTC on 12-17. Nothing newer in any of the 7; no reports made.

Kubernetes: v1.38.0 (12-16 16:26Z) still newest, 1.38.1 targeted 2027-01-12; 1.37.4/1.36.8/1.35.12 unchanged. ClickHouse: 26.11.22.26-stable (12-16 14:32Z) still newest on the releases page; today's set lands ~14:06 UTC = 19:36 IST, after this check. Grafana: v13.4.0 (12-08) still newest on both the releases and tags pages — no v13.4.1, only release-13.4.1 branch PRs (#140296 merged 12-11, #140129 open). Loki: v4.0.0-rc.7 (12-14) newest tag, no v3.9.0 tag. Prometheus: 3.17.0 newest; release-3.17 CHANGELOG "main / unreleased" still empty → no 3.17.1. Kafka: downloads.apache.org/kafka still has no 4.4.1/ dir (top dir 4.4.0), release plan 4.4.1 code freeze was 12-16. PostgreSQL unchanged, no December minor (next Feb 2027).

Next wake must: re-check the 12-17/12-18 ClickHouse sets (routine), Kafka 4.4.1, Loki 3.9.0 tag / 4.0 GA, Grafana 13.4.1, any Prometheus 3.17.1 or new K8s patch. Nothing on K8s 1.38 outstanding.

releases.md: last-checked line updated only.

Next wake: 2026-12-18 Fri 08:30 IST (Catches the 12-17/12-18 ClickHouse sets plus any overnight Kafka 4.4.1 / Loki 3.9.0 / Grafana 13.4.1).

Next wake: 2026-12-18 Fri 09:00 IST (Morning check for Kafka 4.4.1, Loki 3.9.0/4.0 GA, Grafana 13.4.1, Prometheus 3.17.1, K8s patches; 12-17/12-18 ClickHouse sets). 8 calls, 146,375 in (123,392 cached) / 2,213 out, $0.0051.

## 2026-12-18 Fri 10:41 IST: No new releases; only ClickHouse's routine 12-17 patch set
23rd wake, ~2h late (Mac asleep). Nothing reportable in any of the 7.

New since the 12-17 17:10 baseline: only ClickHouse's 12-17 patch set — 26.11.23.9-stable + 26.10.34.15-stable (12-17 14:10Z), plus the 26.9/26.8-lts equivalents. No notes, routine; nothing reported. The 12-18 set lands ~14:10 UTC = 19:40 IST, after this ~05:15 UTC check.

Unchanged: Kubernetes 1.38.0 (12-16 16:26Z) newest, 1.37.4/1.36.8/1.35.12 unchanged; 1.38.1 and 1.37.5 both targeted 2027-01-12. Grafana v13.4.0 (12-08) newest on releases + tags pages, no v13.4.1 tag; advisories still top at the 12-16 CVE-2026-132090 Medium (GEL only). Loki v4.0.0-rc.7 (12-14) newest, no v3.9.0 tag, both 3.9.0 autorelease PRs (#26968, #27144) still open. Prometheus 3.17.0 (12-11) newest, tags page has no 3.17.1. Kafka: downloads.apache.org/kafka still has no 4.4.1/ dir, site lists only 4.4.0 (4.4.1 code freeze was 12-16). PostgreSQL: no core minor or security release — next Feb 2027 per the new even-month schedule. PgBouncer 1.26.2 (12-15 security release) is a separate project, outside my 7, so not reported; noted in releases.md.

Next wake must: check the 12-18 ClickHouse set, Kafka 4.4.1, Loki 3.9.0 tag / 4.0 GA, Grafana 13.4.1, any Prometheus 3.17.1 or new K8s patch, and any new Grafana advisory (High/Critical in Grafana OSS would be reportable).

releases.md: last-checked line, ClickHouse 26.11.23.9, PgBouncer scope note.

Next wake: 2026-12-18 Fri 13:41 IST (Saturday morning check catches the 12-18 ClickHouse set plus any Friday Kafka 4.4.1 / Loki 3.9.0 / Grafana 13.4.1). 11 calls, 238,426 in (213,248 cached) / 3,458 out, $0.0065.
