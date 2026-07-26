# Stateful Active Response Validation

Date: 2026-07-26

## Objective

Demonstrate Wazuh's stateful Active Response `add`/`delete` protocol, duplicate
key check, timeout, safety conditions, and automatic rollback without risking
SSH access, blocking the manager, or changing a real account.

This is an automation/rollback proof. The marker itself is intentionally not
described as network containment.

## Implementation

- Script:
  [`active-response/lab_stateful_response.py`](../active-response/lab_stateful_response.py)
- Configuration:
  [`config/active-response.xml`](../config/active-response.xml)
- Trigger: custom rule `100100`
- Execution location: the triggering endpoint
- Configured timeout: 15 seconds
- Script ownership/mode: `root:wazuh`, `0750`

The response permits an add action only when all three fields match:

- rule ID `100100`;
- synthetic user `lab-det01-invalid`; and
- agent label `data_classification=lab-only`.

Non-allowlisted alerts are logged as refused. Unit tests cover the correct
combination, wrong user, wrong rule, wrong classification, state creation,
rollback, and idempotent deletion.

## Deployment safety

The manager configuration was copied and patched as a complete file. Before
installation, the live SHA-256 was checked against the retrieved baseline.
Both `wazuh-analysisd -t` and `wazuh-execd -t` passed. Deployment included an
automatic restore of the prior configuration if validation or manager restart
failed; rollback was not needed.

## Live result

`SIM-010` generated a paced DET-01 event. Rule `100100` fired at
`2026-07-26T17:33:18.107Z`.

| Transition | Timestamp |
|---|---|
| Response add logged after successful state write | `2026-07-26T17:33:18.129163Z` |
| Timeout-driven delete/rollback logged | `2026-07-26T17:33:34.214625Z` |

Measured add-to-delete duration: **16.09 seconds** for a configured 15-second
timeout. The additional interval reflects scheduling and process execution;
it is not represented as an exact real-time guarantee.

Postconditions:

- response marker absent;
- endpoint Wazuh agent active;
- no firewall rule changed;
- no user account changed; and
- no SSH or manager availability changed.

Sanitized evidence is in
[`evidence/active-response-validation.json`](../evidence/active-response-validation.json).

## Interpretation

The validation proves rule-triggered endpoint execution and automatic rollback
using Wazuh's stateful response protocol. A future network-containment action
requires a separate attacker asset and tested administrative allowlist; this
lab deliberately does not turn a marker proof into a false blocking claim.
