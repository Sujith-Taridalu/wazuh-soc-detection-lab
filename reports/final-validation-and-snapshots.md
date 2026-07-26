# Final Validation and Snapshot Record

Validation date: 2026-07-26  
Environment: VMware Fusion on Apple Silicon  
Scope: Wazuh server and dedicated Ubuntu Linux endpoint only

## Completion result

The Linux-focused Wazuh SOC project passed its final repository, server,
endpoint, detection, response, cleanup, and post-restart checks.

## Repository validation

- Record validation passed for 2 assets, 9 cataloged detections, 10
  simulation/control executions, 7 indexed custom-alert records, and 7
  incident records.
- Five custom detections passed positive and negative fixture tests.
- DET-01, DET-02, DET-03, DET-08, and DET-09 were live-validated.
- The metrics report regenerated without drift.
- Active Response unit tests passed.
- Shell scripts passed syntax validation.
- Checked-in JSON evidence parsed successfully.
- One timing-sensitive failed regression remains intentionally retained in the
  measurements.

## Post-restart service recovery

After graceful shutdown and snapshot creation, the two project VMs were
restarted and checked without temporary privilege:

| Check | Result |
|---|---|
| Wazuh server IP | `192.168.90.132` |
| Linux endpoint IP | `192.168.90.133` |
| Wazuh indexer | Active |
| Wazuh manager | Active |
| Filebeat | Active |
| Wazuh dashboard | Active |
| Dashboard HTTPS result | `302` redirect |
| Endpoint Wazuh agent | Active |
| Endpoint auditd | Active |
| Endpoint rsyslog | Active |
| Agent-to-manager channel | Established to TCP 1514 |
| Active Response marker | Absent |
| Endpoint SSH-key baseline | SHA-256 matched |

## Privilege and identity controls

- Temporary passwordless sudo configuration was removed from both project VMs
  and verified inactive after restart.
- The temporary root console session was closed through graceful VM shutdown.
- The endpoint's original VMware UUID and MAC were preserved after Fusion
  presented a moved/copied prompt, retaining the documented host identity and
  IP.
- No private keys, passwords, raw credentials, or generated Wazuh password
  archives are stored in this repository.

## Recovery points

| VM | Snapshot |
|---|---|
| Wazuh SOC server | `Validated-Linux-SOC-2026-07-26` |
| Linux endpoint | `Validated-Agent-2026-07-26` |

The separate Nessus lab VM was not modified by this project.

## Interpretation

This proves a controlled, single-manager Linux lab. It does not establish
production scale, a production SLA, a measured reduction in MTTR, or completed
Windows coverage. Those limits are intentional and must remain visible in
portfolio and interview claims.
