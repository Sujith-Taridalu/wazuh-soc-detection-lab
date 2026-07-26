# DET-03 Live Validation and Triage

Date: 2026-07-26

## Hypothesis

Replacing root's crontab should produce custom rule `100120` at level 12 and
map to ATT&CK scheduled-task persistence. A non-root crontab replacement must
not trigger the custom rule.

## Baseline and safety

Root had no crontab before the simulation. The test installed one entry that
would call `/usr/bin/logger`; it contained no downloader, payload, or shell
connection. The entry was removed immediately, before its scheduled minute,
and the absent baseline was reverified.

## Tests

- Positive fixture: `(root) REPLACE (root)` — pass
- Negative fixture: `(socagent) REPLACE (socagent)` — custom rule absent
- Live simulation: one root crontab replacement
- Cleanup: root crontab absent after the test

## Live result

| Field | Observed value |
|---|---|
| Event time | `2026-07-26T16:58:44Z` |
| Alert time | `2026-07-26T16:58:46.343Z` |
| Approximate event-to-alert interval | 2.34 seconds |
| Rule | `100120` |
| Severity | 12 |
| ATT&CK | `T1053.003` |
| Indexer | One hit at verification |

The event timestamp has one-second precision, so latency is approximate.
Sanitized evidence is in
[`evidence/det-03-live-alert.json`](../evidence/det-03-live-alert.json).

## Triage

- Disposition: true positive, authorized simulation
- Recorded triage duration: 43 seconds
- Impact: none; the entry never executed
- Containment: test crontab removed
- Recovery: confirmed the pre-test absent baseline

No tuning was required because the non-root negative fixture stayed silent and
the live root replacement matched the expected rule and endpoint.
