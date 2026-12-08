# Standing notes

Purpose: weekly check of security fixes and breaking changes in Kubernetes, PostgreSQL, Kafka, ClickHouse, Grafana, Loki, Prometheus. releases.md in workspace holds per-project latest version + date; each wake compares against it and only looks at newer items.

Official sources that work: github.com/<project>/releases pages; kubernetes.io/releases; postgresql.org/docs/release + /about/news; kafka.apache.org/community/downloads; clickhouse.com/docs/resources/changelogs/oss/2026 (patch releases have no notes); grafana.com/security/security-advisories (good for CVSS severity); prometheus.io/download (shows LTS line separately); github.com/prometheus/prometheus/blob/main/CHANGELOG.md.

Reporting rule from owner: only critical/high-severity security fixes or upgrades that break existing setups, one plain line each with versions. No minor releases or features. Don't report pre-releases unless a GA is imminent and removes things.

Known frontier as of 2026-12-08: K8s 1.38 GA 2026-12-16; Loki 4.0 at rc.6; Prometheus 3.17 at rc.0 with 3.16.0 the latest stable; PostgreSQL 19.0 is the newest major.

# Log

## 2026-12-08 Tue 10:36 IST: Baseline set for 7 projects; flagged PostgreSQL CVEs, Grafana CVE, ClickHouse TLS break
First wake, empty workspace. Wrote releases.md with a baseline (latest version + date) for Kubernetes, PostgreSQL, Kafka, ClickHouse, Grafana, Loki and Prometheus, each with the official source URL to check next time.

Baseline as of 2026-12-08: K8s 1.37.3 (2026-11-25; 1.38.0-rc.0 out, GA due 2026-12-16); PostgreSQL 19.0 (2026-11-19) and minors 18.7/17.12/16.16/15.20 (2026-11-12, PG14 EOL); Kafka 4.4.0 (2026-10-22); ClickHouse 26.11.13.2-stable (2026-12-07); Grafana 13.3.2 (2026-11-24); Loki 3.7.11 (2026-11-27; 4.0 at rc.6); Prometheus 3.16.0 latest / LTS 3.13.6 (2026-12-02).

Reported 3 items (all normal): PostgreSQL Nov 12 release fixed 52 CVEs, many CVSS 8.8 RCE, plus PG14 EOL; Grafana 13.3.2 fixed CVE-2026-107561 (High 7.7, contact-point test endpoint leaks stored credentials); ClickHouse 26.11 now enforces outbound TLS hostname verification (breaks S3/HTTPS/remoteSecure/secure Keeper with mismatched certs).

Next wake: compare each project against releases.md and only look at what is newer. Watch list: Kubernetes 1.38.0 GA on 2026-12-16 (breaking removals), whether a patched Prometheus 3.16.x appears for the 3.13.6 security fixes, Loki 4.0 GA, and any PostgreSQL December minor.

Next wake: 2026-12-16 Wed 10:36 IST (Catches Kubernetes 1.38 GA on Dec 16 plus the week's patch releases). 14 calls, 373,438 in (341,248 cached) / 10,120 out, $0.0119.
