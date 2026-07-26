# DET-01 Fixture Validation

Date: 2026-07-26

## Objective

Verify that custom Wazuh rule `100100` escalates the installed SSH correlation
rule only when eight invalid-user authentication events share one source IP.
The control must remain silent when the event count is distributed across
different sources.

## Implementation

The custom rule is stored in
[`detections/wazuh/lab_ssh_rules.xml`](../detections/wazuh/lab_ssh_rules.xml).
It extends Wazuh rule `5712`, assigns level 12, and maps the behavior to MITRE
ATT&CK techniques `T1110` and `T1021.004`.

The positive and negative fixtures are version-controlled under
`detections/test-fixtures/`. The regression harness is
[`scripts/test_det_01.sh`](../scripts/test_det_01.sh).

## Results

| Test | Expected | Observed | Result |
|---|---|---|---|
| Eight invalid-user events from one source | Rule `100100` fires | Rule `100100` observed | Pass |
| Eight invalid-user events from different sources | Rule `100100` does not fire | Rule `100100` absent | Pass |
| Wazuh ruleset syntax check | No configuration error | Exit status 0 | Pass |
| Manager restart after rule installation | Manager returns active | Active | Pass |
| Full central-stack validation | All checks pass | Passed; indexer green | Pass |

Sanitized console evidence is recorded in
[`evidence/det-01-fixture-test.txt`](../evidence/det-01-fixture-test.txt).

## Interpretation

The negative control is important: it demonstrates that the alert depends on
same-source correlation and not merely on parsing eight valid SSH log lines.
This is a reproducible unit/regression test of the rule logic.

The result does not yet prove end-to-end telemetry collection, alert indexing,
dashboard visibility, analyst triage, or response. Those require a separate
endpoint and bounded live simulation. Accordingly, the detection status is
`fixture-tested`, not `validated`.
