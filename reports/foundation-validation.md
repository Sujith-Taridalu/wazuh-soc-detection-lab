# Phase 1 Foundation Validation

Date: 2026-07-26

## Host baseline

- Hostname: `wazuh-soc`
- OS: Ubuntu 24.04.4 LTS
- Architecture: `aarch64`
- Kernel at validation: `6.8.0-136-generic`
- CPU: 4 vCPU
- Memory: 7.7 GiB
- Swap: 4.0 GiB
- Root filesystem: 56 GiB after online LVM expansion

## Wazuh deployment

- Wazuh installation assistant: 4.14.6
- Installer SHA-256:
  `cb7f4ca737a798e4ed98c73579a6105b4dab45aa967bc1c0154f85ab2951b209`
- Wazuh indexer: active
- Wazuh manager: active
- Filebeat: active
- Wazuh dashboard: active
- Failed systemd units: 0

Package versions:

- `wazuh-indexer`: 4.14.6-1
- `wazuh-manager`: 4.14.6-1
- `filebeat`: 7.10.2-2
- `wazuh-dashboard`: 4.14.6-1

Authenticated component checks:

- Indexer cluster: `wazuh-cluster`
- Indexer status: green
- Indexer nodes: 1
- Indexer data nodes: 1
- Active shards at validation: 23
- Wazuh API version: 4.14.6
- Wazuh API revision: rc2
- Validation script result: passed

## Network validation

- TCP 443: dashboard listening; host receives HTTP 302 login redirect
- TCP 1514: Wazuh agent event channel listening
- TCP 1515: Wazuh agent enrollment listening
- TCP 55000: Wazuh API listening
- TCP 9200: indexer listening on loopback

The dashboard certificate is installer-generated, so an untrusted-chain result
is expected until a trusted lab CA or browser trust entry is configured.

## Manager process validation

Running:

- `wazuh-modulesd`
- `wazuh-monitord`
- `wazuh-logcollector`
- `wazuh-remoted`
- `wazuh-syscheckd`
- `wazuh-analysisd`
- `wazuh-execd`
- `wazuh-db`
- `wazuh-authd`
- `wazuh-apid`

Optional components such as mail, agentless monitoring, external integration,
database output, and syslog output were not configured and are therefore not
treated as failures.
