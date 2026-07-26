# Limitations and Roadmap

## Current limitations

- The initial IPv4 address is DHCP-assigned.
- The dashboard uses an installer-generated certificate.
- The Linux endpoint is resource-constrained to 1 GiB while the Nessus VM is
  concurrently running.
- A Windows endpoint is not yet enrolled.
- One custom detection and one simulated incident case are validated; broader
  coverage and comparable metrics are not yet available.

## Next milestones

1. Create clean baseline snapshots.
2. Add purpose-built Linux audit and FIM telemetry.
3. Create Windows 11 ARM, deploy Sysmon, and enroll it.
4. Prove every telemetry channel with benign events.
5. Implement and regression-test the remaining detections in small batches.
6. Complete two additional investigation records.
7. Implement one allowlisted, time-bounded Active Response action.
8. Generate a metrics report from comparable CSV records.
9. Add optional AI summarization only after more labeled alerts exist.

pfSense and SafeLine are separate later integrations because the current host
is ARM64 and the most reliable free lab paths for those products use x86_64.
