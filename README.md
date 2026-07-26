# Wazuh SOC Detection Engineering & Incident Response Lab

An evidence-driven SOC portfolio lab built on Wazuh 4.14.6. The project is
designed to demonstrate secure SIEM/XDR deployment, endpoint telemetry,
detection engineering, alert triage, incident response, and reversible
automation without publishing invented metrics.

> Current status: The Linux-focused portfolio release is complete. The central
> stack and a dedicated Linux endpoint are deployed; five custom detections,
> ten bounded simulation/control cases, seven incident records, reproducible
> metrics, and one stateful response with verified rollback are documented.
> Windows telemetry remains an explicitly planned cross-platform expansion.
> Only completed, reproducible measurements are reported below.

## What is working

- Ubuntu 24.04.4 LTS ARM64 central server on VMware Fusion
- 4 vCPU, 8 GiB RAM, 4 GiB swap, and a 56 GiB root filesystem
- Wazuh indexer, manager, Filebeat, and dashboard active
- Wazuh dashboard reachable over HTTPS on TCP 443
- Agent enrollment and event channels listening on TCP 1514 and 1515
- Wazuh API listening on TCP 55000
- Local Wazuh indexer bound to loopback on TCP 9200
- SSH administration using a user-scoped Ed25519 key
- No failed systemd units after installation
- Custom SSH correlation rule installed with passing positive and negative
  `wazuh-logtest` fixtures
- Dedicated Ubuntu 24.04 ARM64 endpoint enrolled as active agent `001`
- Live DET-01 alert indexed at level 12 with ATT&CK `T1110` and `T1021.004`
- Live privilege-change and root-crontab detections indexed with structured
  actor/target fields and verified rollback
- Real-time FIM with who-data, process ancestry, content diff, and SHA-256
  rollback verification
- `authorized_keys` persistence detection with a tested `nodiff` privacy
  control
- Six simulated incidents triaged and documented with measured disposition
  times
- Post-change DET-01 live regression with a documented unpaced timing miss and
  successful paced rerun
- Allowlisted stateful Active Response with a 15-second timeout and measured
  add/delete rollback evidence
- Reproducible CSV record validation through Python and GitHub Actions

## Architecture

```mermaid
flowchart LR
    H["Apple Silicon host<br/>VMware Fusion"] --> M
    M["Ubuntu 24.04 ARM64<br/>Wazuh 4.14.6 all-in-one"]
    M --> I["Wazuh indexer<br/>TCP 9200 loopback"]
    M --> W["Wazuh manager<br/>1514 / 1515 / 55000"]
    M --> D["Wazuh dashboard<br/>HTTPS 443"]
    L["Ubuntu 24.04 ARM64 endpoint<br/>agent 001"] -->|"journal / audit / FIM / SCA"| W
    X["Windows 11 ARM<br/>Sysmon + Wazuh agent<br/>planned"] -.-> W
    W --> C["Detection catalog<br/>tests + ATT&CK mappings"]
    W --> R["Incident cases<br/>triage + response + rollback"]
```

See [architecture/lab-architecture.mmd](architecture/lab-architecture.mmd)
and [docs/telemetry-design.md](docs/telemetry-design.md).

## Measured foundation results

| Control | Result | Evidence source |
|---|---:|---|
| Central components active | 4/4 | `systemctl is-active` |
| Failed systemd units | 0 | `systemctl --failed` |
| Dashboard HTTP result | 302 redirect to login | Host-side HTTPS check |
| Indexer health | Green, 1 node, 23 active shards | Authenticated cluster API |
| Wazuh API | 4.14.6, authenticated successfully | Token-based API check |
| Root filesystem after LVM expansion | 56 GiB | `df -h /` |
| Installer version | Wazuh 4.14.6 | Official installation assistant |
| Installer SHA-256 | `cb7f4ca737a798e4ed98c73579a6105b4dab45aa967bc1c0154f85ab2951b209` | Host-recorded download hash |
| Enrolled non-manager endpoints | 1 active | Manager `agent_control` |
| Fixture-regression-tested detections | 5 | Positive and negative controls |
| Validated custom detections | 5 | Tests + live simulations + indexed alerts |
| Approximate event-to-alert intervals | 0.33–2.34 seconds | One-second source timestamp precision |
| Executed simulation/control cases | 10 total; 9 passed, 1 failed | Failed timing-sensitive run retained |
| Completed simulated incident cases | 7 | Six human triage + one automated-response case |
| Stateful response rollback | 16.09 seconds | 15-second configured timeout |

The project deliberately does **not** claim “12 correlation rules,” “40% lower
MTTR,” or similar numbers until comparable measurements exist.

The full generated calculation is in
[`reports/metrics-summary.md`](reports/metrics-summary.md) and is checked for
drift in GitHub Actions.

Final recovery, privilege-removal, and snapshot evidence is in
[`reports/final-validation-and-snapshots.md`](reports/final-validation-and-snapshots.md).

## Detection roadmap

The acceptance target is at least eight bounded simulations and five
regression-tested custom detections:

| ID | Scenario | MITRE ATT&CK | Status |
|---|---|---|---|
| DET-01 | Repeated failed SSH authentication | T1110 / T1021.004 | Validated |
| DET-02 | Linux sudo group membership change | T1098 / T1548.003 | Validated |
| DET-03 | Root crontab persistence modification | T1053.003 | Validated |
| DET-04 | Suspicious or encoded PowerShell | T1059.001 | Planned |
| DET-05 | Windows local administrator change | T1136.001 / T1098 | Planned |
| DET-06 | Windows service creation | T1543.003 | Planned |
| DET-07 | Registry Run-key modification | T1547.001 | Planned |
| DET-08 | Protected configuration modification | T1565.001 | Validated |
| DET-09 | SSH authorized keys persistence | T1098.004 | Validated |

Each detection must pass positive and negative `wazuh-logtest` fixtures plus a
bounded live validation before its status changes to `validated`.

## Repository map

```text
.
├── architecture/                 # Network and data-flow diagrams
├── data/                         # Source-of-truth project records
├── detections/                   # Wazuh rules and test fixtures
├── docs/                         # Runbooks, standards, and playbooks
├── evidence/                     # Sanitized proof only
├── incidents/                    # Investigation case records
├── reports/                      # Reproducible measurements
├── scripts/                      # Validation and metrics tooling
├── simulations/                  # Bounded test procedures
└── tests/                        # Automated repository checks
```

## Safety model

- Only user-owned lab systems are in scope.
- No unbounded denial-of-service, credential theft, malware deployment, or
  third-party scanning.
- Every scenario has a defined duration or event count.
- Raw logs, credentials, private keys, and generated Wazuh password archives
  are excluded from Git.
- Active Response is introduced only after detection stability, with an
  administrative allowlist, timeout, audit trail, and tested rollback.
- AI output may summarize sanitized alerts but cannot trigger containment.

## Validate the repository

```bash
python3 scripts/validate_records.py
```

The same command runs in `.github/workflows/validate.yml`.

## Résumé gate

The Linux-focused release meets its portfolio gate:

- at least eight safely executed scenarios: **10 executed**;
- at least five regression-tested custom detections: **5 validated**;
- three complete incident cases: **7 closed records**;
- benign/negative controls: **included in every validated detection**;
- one time-bounded response action: **15-second timeout with rollback**; and
- reproducible metrics: **generated from version-controlled CSV records and
  checked in CI**.

Windows telemetry is not represented as completed work. Add Windows-specific
claims only after DET-04 through DET-07 have equivalent fixtures, live evidence,
triage records, and cleanup verification.

See [`docs/resume-and-interview-guide.md`](docs/resume-and-interview-guide.md)
for defensible résumé bullets and interview boundaries.
