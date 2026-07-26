# Detection Engineering Standard

Every detection moves through these states:

`planned → drafted → fixture-tested → live-tested → tuned → validated`

## Required fields

- unique detection ID and Wazuh rule ID;
- hypothesis and threat behavior;
- data source and prerequisites;
- severity rationale;
- ATT&CK mapping with evidence;
- expected positive fields;
- negative and benign conditions;
- alert investigation questions;
- false-positive notes;
- containment recommendation; and
- rollback or suppression plan.

## Testing

1. Run at least one positive fixture through `wazuh-logtest` for ordinary log
   events. For internally generated events such as syscheck/FIM, unit-test the
   decoded-field filter and prove it with a bounded live event.
2. Run at least one negative or benign fixture using the same test method.
3. Execute a bounded live scenario.
4. Confirm the alert appears with the expected fields.
5. Record event time, alert time, and detection latency.
6. Tune only with a written rationale.
7. Re-run every existing fixture after a rule change.

Rule counts are publishable only when `status=validated` in
`data/detections.csv`.
