# Reproducible Lab Metrics

Generated from version-controlled CSV records through 2026-07-26.

| Metric | Result |
|---|---:|
| Detection catalog entries | 9 |
| Validated custom detections | 5 |
| Distinct ATT&CK technique IDs in validated detections | 7 |
| Distinct validated data-source profiles | 5 |
| Executed simulation/control cases | 10 |
| Passed cases | 9 |
| Failed cases retained for analysis | 1 |
| Case pass rate | 90% |
| Cleanup verified | 10/10 |
| Indexed custom-alert records | 7 |
| Closed simulated incident records | 7 |
| Stateful automated-response validations | 1 |
| Approximate event-to-alert interval, median | 1.95 seconds |
| Approximate event-to-alert interval, range | 0.33–2.34 seconds |
| Human recorded triage duration, median | 49.5 seconds |
| Human recorded triage duration, range | 42–93 seconds |

## Interpretation limits

- These are controlled single-node lab results, not production SLAs.
- Source event timestamps have one-second precision, so detection latency is approximate.
- Triage durations measure these scripted simulations and are not an MTTR reduction claim.
- The failed unpaced SSH regression remains in the denominator.
