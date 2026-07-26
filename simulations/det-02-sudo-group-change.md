# DET-02 — Sudo Group Membership Change

## Goal

Detect a synthetic user being added to the privileged `sudo` group.

## Safety boundary

- Target only `AST-002`.
- Use the synthetic account `lab-priv-test`.
- Do not set a password or permit login.
- Add the account to `sudo` once, verify the alert, then delete it.
- Verify cleanup with `getent passwd` and `getent group sudo`.

## Detection chain

1. Linux `gpasswd` emits structured group-change telemetry.
2. Wazuh decoder `gpasswdgpasswd-fields` extracts actor, target user, and group.
3. Wazuh rule `2961` identifies additions to `sudo`.
4. Lab rule `100110` assigns lab severity and ATT&CK context.

## ATT&CK

- T1098 — Account Manipulation
- T1548.003 — Sudo and Sudo Caching

## Result

Completed on 2026-07-26. Positive and negative fixtures passed, live rule
`100110` was indexed at level 12, and the account and group membership were
removed. See
[`reports/det-02-live-validation.md`](../reports/det-02-live-validation.md).
