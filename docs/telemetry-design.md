# Telemetry Design

## Linux endpoint

Confirmed on `AST-002`:

- systemd journal, including live `sshd` validation;
- `/var/log/audit/audit.log`;
- `/var/log/dpkg.log`;
- file-integrity monitoring of the default high-value paths;
- centralized real-time FIM for `/etc/wazuh-lab` with who-data, content diff,
  old/new hashes, and scoped agent labels;
- real-time who-data FIM for `authorized_keys` with a `nodiff` privacy control;
- system, package, process, port, and user inventory; and
- CIS Ubuntu 24.04 Security Configuration Assessment.

Planned additions:

- purpose-built auditd rules for identity, privilege, and persistence events;
- Nginx access and error logs for web telemetry.

## Windows endpoint

Planned sources:

- Windows Security log
- Sysmon Operational log
- PowerShell Operational log
- Windows Defender Operational log
- System log for service creation
- registry and file-integrity monitoring
- package, process, port, and user inventory
- Wazuh security configuration assessment

## Quality requirements

For each source, record:

- owning asset;
- collection path or channel;
- expected event types;
- timestamp source and time zone;
- Wazuh decoder/rule dependency;
- retention and sensitivity;
- sample benign event;
- sample controlled malicious-like event; and
- a query proving ingestion.
