# DET-02 Live Validation and Triage

Date: 2026-07-26

## Hypothesis

Adding a user to Linux's privileged `sudo` group should produce custom rule
`100110` at level 12 with actor, target-user, and group fields. Adding a user
to a non-privileged group must not trigger the custom rule.

## Tests

- Positive fixture: `lab-priv-test` added to `sudo` — pass
- Negative fixture: the same user added to `developers` — custom rule absent
- Live simulation: locked, non-login synthetic account added once to `sudo`
- Cleanup: membership removed and synthetic account deleted

## Live result

| Field | Observed value |
|---|---|
| Event time | `2026-07-26T16:57:54Z` |
| Alert time | `2026-07-26T16:57:56.310Z` |
| Approximate event-to-alert interval | 2.31 seconds |
| Rule | `100110` |
| Severity | 12 |
| Actor | `root` |
| Target user | `lab-priv-test` |
| Group | `sudo` |
| ATT&CK | `T1098`, `T1548.003` |
| Indexer | One hit at verification |

The event timestamp has one-second precision, so latency is approximate.
Sanitized evidence is in
[`evidence/det-02-live-alert.json`](../evidence/det-02-live-alert.json).

## Triage

- Disposition: true positive, authorized simulation
- Recorded triage duration: 93 seconds
- Impact: none; the account was locked, had no login shell, and was deleted
- Containment: test account and sudo membership removed
- Cleanup validation: `getent passwd` and `getent group sudo` showed no
  remaining test identity

No tuning was required because the non-privileged-group negative fixture stayed
silent while the live privileged change produced all expected fields.
