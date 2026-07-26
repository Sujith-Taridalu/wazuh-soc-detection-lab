# Linux Endpoint Onboarding

Date: 2026-07-26

## Asset

- Asset ID: `AST-002`
- Hostname: `linux-endpoint-01`
- OS: Ubuntu 24.04.4 LTS
- Architecture: `aarch64`
- VMware resources: 1 vCPU, 1 GiB memory, 20 GiB virtual disk
- Network: VMware NAT, `192.168.90.133`
- Administration: Ed25519 key authentication; password authentication disabled

The VM was built from Canonical's released Ubuntu 24.04 ARM64 cloud image. Its
SHA-256 digest matched the accompanying official `SHA256SUMS` entry:

`2eaec7286c49fdea713dddabcf5012cafa7097a658e916acb48f4bc5fdc8e419`

## Agent

- Wazuh agent ID: `001`
- Wazuh agent version: 4.14.6
- Package architecture: ARM64
- Manager: `192.168.90.132`
- Enrollment: successful
- Manager-reported status: active
- Package update policy: held to prevent accidental manager/agent skew

Manager-side inventory reported the endpoint kernel as
`6.8.0-136-generic` on `aarch64`. The first FIM scan completed successfully.

## Telemetry confirmed at onboarding

- systemd journal, including `sshd`
- auditd log
- dpkg package log
- file integrity monitoring
- system and package inventory
- CIS Ubuntu 24.04 Security Configuration Assessment

Live validation of `sshd` journal ingestion is recorded in
[`det-01-live-validation.md`](det-01-live-validation.md).
