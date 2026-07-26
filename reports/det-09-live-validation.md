# DET-09 SSH Authorized Keys Validation and Triage

Date: 2026-07-26

## Objective

Detect an unauthorized-style public-key addition to a user's
`authorized_keys` file while retaining hashes and who-data and preventing key
content from being copied into alert evidence.

## Controls

The centralized
[`config/agent.conf`](../config/agent.conf) monitors
`/home/socagent/.ssh` using real-time who-data FIM and declares
`authorized_keys` as `nodiff`.

The decoded-field unit test verified:

- rule `100140` extends file-modified rule `550` and file-added rule `554`;
- the PCRE2 filter matches only `authorized_keys`;
- severity remains level 13;
- ATT&CK `T1098.004` is present; and
- the `nodiff` privacy control remains configured.

## Live negative control

Changing `/home/socagent/.ssh/lab-note` produced default FIM rule `550` at
`2026-07-26T17:13:53.659Z`. Custom rule `100140` had zero indexed hits after
that event.

## Live positive result

One disposable public key was appended while the original authorized key
remained present. The private half was never deployed to the endpoint.

| Field | Observed value |
|---|---|
| Event time | `2026-07-26T17:14:59Z` |
| Alert time | `2026-07-26T17:14:59.329Z` |
| Approximate event-to-alert interval | 0.33 seconds |
| Rule | `100140` |
| Severity | 13 |
| ATT&CK | `T1098.004` |
| FIM mode | `whodata` |
| Login user | `socagent` |
| Effective user | `root` |
| Process | `/usr/bin/cp` |
| Indexer | One hit at verification |
| Diff content | Truncated by `nodiff` |

The event timestamp has one-second precision, so latency is approximate.
Sanitized evidence is in
[`evidence/det-09-live-alert.json`](../evidence/det-09-live-alert.json).

## Triage and rollback

- Disposition: true positive, authorized simulation
- Recorded triage duration: 48 seconds
- Impact: none; the additional key was disposable and removed
- Original SHA-256:
  `210e0b2051c6ac9ff620b22b00d19069fee7245fe212f675a6f63550d7d2fb21`
- Cleanup: original `authorized_keys` content restored, hash verified, and
  same-directory control file removed

The test demonstrates a useful privacy tradeoff: analysts retain file
identity, hashes, actor, effective user, and process metadata without storing
the key material itself.
