# Résumé and Interview Guide

## Project title

**Wazuh SOC Detection Engineering & Incident Response Lab**

## Résumé bullets

- Built an ARM64 Wazuh 4.14.6 SOC lab with a single-node
  manager/indexer/dashboard and an Ubuntu endpoint, centralizing journald,
  auditd, file-integrity, security-configuration, and asset-inventory telemetry
  while maintaining green indexer health and reproducible CI validation.
- Engineered and live-validated 5 custom detections for SSH brute force, sudo
  privilege changes, cron persistence, protected-file tampering, and SSH
  authorized-key persistence; mapped coverage to 7 MITRE ATT&CK techniques and
  executed 10 bounded positive/negative cases with 10/10 cleanup verification.
- Investigated and documented 7 simulated incident/response records, measuring
  approximate 0.33–2.34 second lab event-to-alert intervals and a 49.5-second
  median human triage time; implemented an allowlisted stateful Active Response
  with a 15-second timeout and verified rollback in 16.09 seconds.

Use no more than two of these bullets when space is limited. Keep the word
**lab** and do not present the measurements as production results.

## 60-second interview explanation

I built the project to demonstrate the full detection lifecycle rather than
just installing a SIEM. I deployed Wazuh on an Ubuntu ARM64 server, enrolled a
separate Ubuntu endpoint, and collected authentication, audit, journald, FIM,
SCA, and inventory telemetry. I wrote five custom detections with positive and
negative regression fixtures, then ran bounded live simulations and verified
the indexed alerts, ATT&CK mappings, triage decisions, and cleanup. I retained
one timing-sensitive failed run instead of hiding it and adjusted the simulator
pacing based on that result. Finally, I added a tightly allowlisted,
marker-only stateful response with a 15-second timeout and verified automatic
rollback. The repository generates its metrics from CSV records and checks
them in CI.

## Be ready to demonstrate

1. Explain the architecture and why the indexer is loopback-bound.
2. Walk through one XML rule and its positive and negative fixture.
3. Show a sanitized alert and connect its fields to the incident record.
4. Explain the failed unpaced DET-01 regression and the pacing correction.
5. Explain why the response is allowlisted, marker-only, time-bounded, and
   reversible.
6. Regenerate the metrics and run the repository validator.

## Claims to avoid

- Do not claim 12 rules; five custom detections are validated.
- Do not claim a 40% MTTR reduction; there is no before/after baseline.
- Do not call 0.33–2.34 seconds a production SLA.
- Do not claim Windows or Sysmon work until those cases are actually built and
  evidenced.
- Do not describe the marker-only response as blocking a real attacker.

## Honest quality assessment

This is a strong junior SOC/detection-engineering portfolio project because it
contains real telemetry, tested detection logic, live indexed alerts, negative
controls, incident records, reversible automation, reproducible metrics, and
documented limitations. Its largest remaining gap is cross-platform coverage:
a Windows endpoint with Sysmon and equivalent live evidence would materially
strengthen it for Microsoft-heavy SOC roles.
