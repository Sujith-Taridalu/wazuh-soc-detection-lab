# DET-08 — Protected Configuration Modification

## Goal

Detect and attribute a modification to
`/etc/wazuh-lab/protected.conf` using real-time Wazuh FIM, who-data, and
content-diff telemetry.

## Safety boundary

- Target only the dedicated `/etc/wazuh-lab` directory on `AST-002`.
- Record the baseline SHA-256 before the change.
- Use non-sensitive synthetic configuration content.
- Restore the exact baseline and verify its SHA-256.
- Modify `benign.conf` as a negative path-control test.

## Detection chain

1. Centralized `agent.conf` enables real-time, who-data, and report-changes FIM.
2. Wazuh rule `550` identifies an integrity checksum change.
3. Lab rule `100130` matches only `protected.conf` and assigns level 12.
4. Indexed fields provide hashes, diff, login/effective users, and process
   ancestry for triage.

## ATT&CK

- T1565.001 — Stored Data Manipulation

## Result

Completed on 2026-07-26. Decoded-field fixtures passed, the live benign path
produced only default FIM rule `550`, and the protected path produced indexed
custom rule `100130` with who-data and content-diff fields. Both files were
restored to their recorded SHA-256 baselines. See
[`reports/det-08-live-validation.md`](../reports/det-08-live-validation.md).
