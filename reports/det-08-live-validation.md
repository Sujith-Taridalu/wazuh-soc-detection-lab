# DET-08 Live FIM Validation and Triage

Date: 2026-07-26

## Objective

Detect modifications to one protected configuration file while allowing
ordinary FIM visibility for other files in the same monitored directory.
Capture attribution, hashes, and content changes for analyst triage.

## Centralized telemetry configuration

The version-controlled
[`config/agent.conf`](../config/agent.conf) applies only to
`linux-endpoint-01`. It enables:

- real-time FIM on `/etc/wazuh-lab`;
- Linux who-data attribution;
- content-change reporting; and
- lab-role and data-classification labels.

The configuration passed `verify-agent-conf`, distributed through the Wazuh
default agent group, and appeared in the endpoint's shared configuration before
the agent was restarted.

## Regression tests

Syscheck events are internally generated and cannot be recreated from an
ordinary one-line log alone. The
[`scripts/test_det_08.py`](../scripts/test_det_08.py) unit test therefore
validates rule `100130`'s parent rule, level, PCRE2 path filter, ATT&CK mapping,
and positive/negative decoded-field fixtures. The complete data path is then
tested live.

Results:

- Protected-path decoded fixture: pass
- Benign-path decoded fixture: custom rule absent
- Existing DET-02 and DET-03 fixture regressions after deployment: pass
- Wazuh ruleset syntax validation: pass

## Live negative control

Modifying `/etc/wazuh-lab/benign.conf` produced default FIM rule `550` in
who-data mode at `2026-07-26T17:06:33.605Z`. The Wazuh indexer contained zero
hits for custom rule `100130` after that event. This proves the custom rule did
not indiscriminately escalate every modification in the monitored directory.

## Live positive result

| Field | Observed value |
|---|---|
| Event time | `2026-07-26T17:07:11Z` |
| Alert time | `2026-07-26T17:07:11.739Z` |
| Approximate event-to-alert interval | 0.74 seconds |
| Rule | `100130` |
| Severity | 12 |
| ATT&CK | `T1565.001` |
| FIM mode | `whodata` |
| Login user | `socagent` |
| Effective user | `root` |
| Process | `/usr/bin/cp` |
| Parent process | `/usr/bin/sudo` |
| Indexer | One hit at verification |

The alert included old/new SHA-256 values, changed attributes, and a content
diff. The event timestamp has one-second precision, so latency is approximate.
Sanitized evidence is in
[`evidence/det-08-live-alert.json`](../evidence/det-08-live-alert.json).

## Triage and rollback

- Disposition: true positive, authorized simulation
- Recorded triage duration: 42 seconds
- Impact: none; the configuration was synthetic and lab-only
- Protected-file baseline SHA-256:
  `741f88078b57430abe4db7a67e2099dd734490ac75e1f61e7f46a9dab21a1a0d`
- Benign-file baseline SHA-256:
  `418128ac12869cda31046760161a8770ee24e63359625849f3bd28a603b3bd13`
- Cleanup: both files restored and both baseline hashes verified

No tuning change was required because the protected path fired and the
same-directory benign path remained below the custom rule.
