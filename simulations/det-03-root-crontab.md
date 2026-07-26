# DET-03 — Root Crontab Persistence

## Goal

Detect a bounded change to root's crontab as a scheduled-task persistence
technique.

## Safety boundary

- Target only `AST-002`.
- Preserve and restore any pre-existing root crontab exactly.
- Use a harmless `logger` command; no downloader, reverse shell, or payload.
- Remove the lab entry immediately after alert generation.
- Verify the restored crontab matches its pre-test state.

## Detection chain

1. `crontab` emits a `REPLACE (root)` journal event.
2. Wazuh rule `2833` identifies root crontab changes.
3. Lab rule `100120` assigns level 12 and ATT&CK `T1053.003`.

## Result

Completed on 2026-07-26. Positive and negative fixtures passed, live rule
`100120` was indexed at level 12, and the confirmed-empty root crontab
baseline was restored. See
[`reports/det-03-live-validation.md`](../reports/det-03-live-validation.md).
