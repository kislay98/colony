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
