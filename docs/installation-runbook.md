# Installation Runbook

## Central VM

| Setting | Value |
|---|---|
| Hypervisor | VMware Fusion |
| Guest | Ubuntu Server 24.04.4 LTS ARM64 |
| Hostname | `wazuh-soc` |
| CPU | 4 vCPU |
| RAM | 8 GiB |
| Disk | 60 GB dynamically allocated |
| Network | VMware NAT |
| Initial IPv4 lease | `192.168.90.132/24` |

## Completed procedure

1. Verified the official Ubuntu Server ARM64 ISO SHA-256.
2. Installed Ubuntu Server with LVM and OpenSSH.
3. Updated the Ubuntu installer before installation after the original
   installer session crashed.
4. Created the non-root administrative account `socadmin`.
5. Added a host Ed25519 public key to `socadmin` for automation.
6. Expanded `/dev/ubuntu-vg/ubuntu-lv` from 28.47 GiB to the available LVM
   capacity; `resize2fs` completed online.
7. Applied all available Ubuntu updates and installed prerequisites.
8. Downloaded Wazuh’s official 4.14 installation assistant.
9. Recorded installer SHA-256:
   `cb7f4ca737a798e4ed98c73579a6105b4dab45aa967bc1c0154f85ab2951b209`.
10. Ran the all-in-one installation for Wazuh 4.14.6.
11. Verified the manager, indexer, Filebeat, and dashboard services.
12. Verified HTTPS access from the host and expected login redirection.

## Validation commands

```bash
systemctl is-active wazuh-indexer
systemctl is-active wazuh-manager
systemctl is-active filebeat
systemctl is-active wazuh-dashboard
systemctl --failed
ss -lntup
/var/ossec/bin/wazuh-control status
df -h /
```

Expected central ports:

| Port | Purpose | Exposure |
|---:|---|---|
| 443/tcp | Wazuh dashboard | Lab network |
| 1514/tcp | Agent event channel | Lab network |
| 1515/tcp | Agent enrollment | Lab network |
| 55000/tcp | Wazuh API | Lab network |
| 9200/tcp | Wazuh indexer | Loopback only in this deployment |
| 22/tcp | SSH administration | Lab network |

## Secrets

The generated Wazuh archive is retained only on the VM under root ownership.
It is excluded from Git. Dashboard access details must be stored in a password
manager and rotated before any wider network exposure.

