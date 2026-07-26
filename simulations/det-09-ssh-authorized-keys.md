# DET-09 — SSH Authorized Keys Persistence

## Goal

Detect a new public key appended to `socagent`'s `authorized_keys` file while
preserving attribution and hashes without copying key contents into the alert.

## Safety boundary

- Target only `AST-002`.
- Record the original `authorized_keys` SHA-256.
- Add one disposable lab public key; never deploy its private key.
- Restore the exact original file and verify its SHA-256.
- Modify a same-directory `lab-note` file as a negative control.
- Remove the control file after testing.

## Detection chain

1. Centralized real-time who-data FIM monitors `/home/socagent/.ssh`.
2. The `nodiff` control suppresses `authorized_keys` content from alerts.
3. Wazuh rules `550` and `554` identify modified or new files.
4. Lab rule `100140` matches only `authorized_keys` and assigns level 13.

## ATT&CK

- T1098.004 — SSH Authorized Keys

## Result

Completed on 2026-07-26. The same-directory control produced only default FIM
rule `550`; `authorized_keys` produced indexed custom rule `100140` at level
13; the diff was truncated by `nodiff`; and the original SHA-256 baseline was
restored. See
[`reports/det-09-live-validation.md`](../reports/det-09-live-validation.md).
