# Scope and Rules of Engagement

## Authorization

This lab is limited to systems owned and controlled by the project author.
Authorization does not extend to public targets, employer infrastructure,
third-party accounts, or neighboring devices.

## In scope

- `wazuh-soc` — Ubuntu 24.04 ARM64 Wazuh central server
- A dedicated Linux endpoint created or explicitly approved for this lab
- A dedicated Windows 11 ARM endpoint created for this lab
- VMware NAT or host-only networks used by those systems
- The host browser and local validation scripts

## Out of scope

- Public IP addresses and internet services
- The host’s normal user data
- Destructive malware, ransomware, credential dumping, persistence that
  survives the documented cleanup, or uncontrolled denial-of-service
- Existing project VMs unless separately approved

## Simulation controls

Every simulation record must define:

1. exact source and target assets;
2. ATT&CK technique and detection hypothesis;
3. maximum event count or duration;
4. expected telemetry and rule;
5. abort criteria;
6. cleanup and rollback commands; and
7. evidence to retain.

## Data handling

- Keep raw logs in `evidence/private/` or outside the repository.
- Publish only sanitized event excerpts needed to prove the result.
- Remove usernames, IP addresses, tokens, cookies, host keys, and credentials
  unless they are synthetic lab values.
- Never commit Wazuh’s generated password archive.

