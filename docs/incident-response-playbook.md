# Incident Response Playbook

## 1. Intake

- Preserve the alert ID, timestamp, agent, rule ID, source, and destination.
- Confirm collection health and clock alignment.
- State the initial hypothesis without treating it as fact.

## 2. Triage

- Validate the triggering event in the original telemetry.
- Search for earlier activity by the same entity.
- Identify affected users, hosts, processes, files, and network peers.
- Record both supporting and conflicting evidence.

## 3. Decision

Classify as:

- true positive;
- benign true positive;
- false positive;
- insufficient evidence; or
- duplicate.

Document confidence and the exact facts supporting the decision.

## 4. Containment

Use the least disruptive reversible action. An automated block requires:

- an exact validated rule ID;
- an administrative allowlist;
- a defined timeout;
- action logging;
- a dry-run path; and
- a tested rollback.

## 5. Recovery and closure

- Reverse temporary containment.
- Confirm normal service and administrative access.
- Preserve sanitized evidence.
- Record detection or playbook improvements.
- Calculate response metrics from timestamps, not estimates.

