# DET-01 Post-Change Live Regression

Date: 2026-07-26

## Purpose

Re-run DET-01 after adding centralized labels, two real-time FIM paths, and
four additional custom rules. This checks that later ruleset and telemetry
changes did not break the original SSH correlation.

## Unpaced run

At `2026-07-26T17:22:49Z`, the simulator opened exactly eight invalid-user SSH
connections. The endpoint journal contained all eight `Invalid user` events,
and Wazuh produced eight base rule `5710` alerts. Rule `5712` and custom rule
`100100` did not fire.

All connections completed in the same second. The simulator originally had no
delay, making this live regression timing-sensitive even though its static
eight-event fixture passed. The run is retained as failed `SIM-008`; it is not
discarded or reclassified as a success.

## Reproducibility fix

The version-controlled
[`scripts/simulate_det_01.sh`](../scripts/simulate_det_01.sh) was changed to
wait 250 milliseconds after each attempt. The event count stayed at exactly
eight and the total remained far below the 120-second detection window.

Wazuh Manager was restarted to clear only the previous in-memory correlation
window. Agent `001` was confirmed active before rerunning.

## Paced run result

`SIM-009` ran from `2026-07-26T17:24:59Z` to
`2026-07-26T17:25:02Z`.

| Field | Observed value |
|---|---|
| Attempts | 8 |
| Inter-attempt delay | 250 ms |
| Event time | `2026-07-26T17:25:02Z` |
| Alert time | `2026-07-26T17:25:04.062Z` |
| Approximate event-to-alert interval | 2.06 seconds |
| Rule | `100100` |
| Severity | 12 |
| Cumulative indexed DET-01 alerts | 2 |

Sanitized evidence is stored in
[`evidence/det-01-regression-live-alert.json`](../evidence/det-01-regression-live-alert.json).

## Conclusion

DET-01 still functions after the expanded ruleset, but the simulator requires
minimal pacing for deterministic live correlation on this single-node,
resource-constrained lab. This is a lab reproducibility finding, not a claim
that production password guessing always arrives at a fixed rate.
