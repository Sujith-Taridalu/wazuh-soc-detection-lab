# DET-01 Live Validation and Triage

Date: 2026-07-26

## Hypothesis

Eight SSH attempts against a non-existent account from the same source within
120 seconds should produce Wazuh custom rule `100100` at level 12. Attempts
distributed across different sources should not produce the custom alert.

## Prerequisites

- `AST-001`: Wazuh 4.14.6 manager/indexer at `192.168.90.132`
- `AST-002`: Wazuh agent 4.14.6 at `192.168.90.133`
- Custom rule `100100` installed and syntax-tested
- Positive and negative fixture tests passed

## Bounded procedure

The version-controlled
[`scripts/simulate_det_01.sh`](../scripts/simulate_det_01.sh) created a
disposable Ed25519 key and made exactly eight SSH authentication attempts from
`AST-001` to the synthetic, non-existent user `lab-det01-invalid` on
`AST-002`. It did not use a password list, target a real account, or leave the
private VMware NAT network.

- Start: `2026-07-26T16:50:25Z`
- Finish: `2026-07-26T16:50:26Z`
- Attempt count: 8
- Cleanup: disposable key directory removed by the script

## Detection result

| Field | Observed value |
|---|---|
| Agent | `001` / `linux-endpoint-01` |
| Telemetry location | `journald` |
| Source | `192.168.90.132` |
| Event time | `2026-07-26T16:50:26Z` |
| Alert time | `2026-07-26T16:50:27.951Z` |
| Rule | `100100` |
| Severity | 12 |
| ATT&CK | `T1110`, `T1021.004` |
| Manager alert stream | Present |
| Wazuh indexer | Present; one hit at verification |

The measured event-to-alert interval was approximately 1.95 seconds. The
source event has one-second timestamp precision, so this value is reported as
an approximate lab measurement rather than a universal latency claim.

Sanitized alert evidence is stored in
[`evidence/det-01-live-alert.json`](../evidence/det-01-live-alert.json).

## Analyst triage

- Disposition: true positive, authorized lab simulation
- Triage duration: 79 seconds from alert timestamp to recorded disposition
- Impact: none; the username was synthetic and authentication never succeeded
- Containment: not required; the script stopped at its eight-attempt boundary
- Recovery: not required
- Escalation: not required

The source matched the approved simulation asset and time window, the target
was in scope, the account did not exist, and there was no successful follow-on
authentication. These facts distinguish the alert from an uncontrolled attack.

## Tuning decision

No rule change was required. The positive fixture, different-source negative
fixture, and bounded live test all produced the expected results. The rule is
therefore marked `validated`; future ruleset changes must rerun the fixtures.
