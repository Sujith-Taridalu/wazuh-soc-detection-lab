#!/usr/bin/env python3
"""Validate the lab's source-of-truth CSV records without third-party modules."""

from __future__ import annotations

import csv
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

SCHEMAS = {
    "assets.csv": {
        "asset_id",
        "hostname",
        "role",
        "os",
        "architecture",
        "ip_address",
        "owner",
        "environment",
        "status",
        "evidence",
    },
    "detections.csv": {
        "detection_id",
        "rule_id",
        "title",
        "data_source",
        "attack_technique",
        "status",
        "positive_fixture",
        "negative_fixture",
        "live_tested",
        "notes",
    },
    "simulations.csv": {
        "simulation_id",
        "detection_id",
        "executed_at",
        "source_asset",
        "target_asset",
        "boundary",
        "expected_result",
        "actual_result",
        "status",
        "evidence",
        "cleanup_verified",
    },
    "alerts.csv": {
        "alert_id",
        "simulation_id",
        "detection_id",
        "event_time",
        "alert_time",
        "agent",
        "rule_id",
        "severity",
        "disposition",
        "triage_seconds",
        "evidence",
    },
    "incidents.csv": {
        "incident_id",
        "alert_id",
        "opened_at",
        "closed_at",
        "classification",
        "impact",
        "containment",
        "recovery",
        "lessons",
        "evidence",
    },
}

DETECTION_STATES = {
    "planned",
    "drafted",
    "fixture-tested",
    "live-tested",
    "tuned",
    "validated",
}


def read_csv(name: str) -> list[dict[str, str]]:
    path = DATA / name
    if not path.is_file():
        raise ValueError(f"missing required file: {path.relative_to(ROOT)}")
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        actual = set(reader.fieldnames or [])
        if actual != SCHEMAS[name]:
            missing = sorted(SCHEMAS[name] - actual)
            extra = sorted(actual - SCHEMAS[name])
            raise ValueError(f"{name}: schema mismatch; missing={missing}, extra={extra}")
        return list(reader)


def require_unique(rows: list[dict[str, str]], field: str, name: str) -> set[str]:
    values = [row[field].strip() for row in rows if row[field].strip()]
    if len(values) != len(set(values)):
        raise ValueError(f"{name}: duplicate {field}")
    return set(values)


def verify_evidence(rows: list[dict[str, str]], name: str) -> None:
    for line, row in enumerate(rows, start=2):
        evidence = row.get("evidence", "").strip()
        if evidence and not (ROOT / evidence).exists():
            raise ValueError(f"{name}:{line}: missing evidence path {evidence}")


def main() -> int:
    try:
        tables = {name: read_csv(name) for name in SCHEMAS}
        asset_ids = require_unique(tables["assets.csv"], "asset_id", "assets.csv")
        detection_ids = require_unique(
            tables["detections.csv"], "detection_id", "detections.csv"
        )
        simulation_ids = require_unique(
            tables["simulations.csv"], "simulation_id", "simulations.csv"
        )
        alert_ids = require_unique(tables["alerts.csv"], "alert_id", "alerts.csv")
        require_unique(tables["incidents.csv"], "incident_id", "incidents.csv")

        for line, row in enumerate(tables["detections.csv"], start=2):
            if row["status"] not in DETECTION_STATES:
                raise ValueError(
                    f"detections.csv:{line}: invalid status {row['status']!r}"
                )
            if row["status"] == "validated":
                required = ("rule_id", "positive_fixture", "negative_fixture")
                missing = [field for field in required if not row[field].strip()]
                if missing or row["live_tested"].lower() != "true":
                    raise ValueError(
                        f"detections.csv:{line}: validated detection lacks tests "
                        f"or fields {missing}"
                    )

        for line, row in enumerate(tables["simulations.csv"], start=2):
            if row["detection_id"] not in detection_ids:
                raise ValueError(
                    f"simulations.csv:{line}: unknown detection_id "
                    f"{row['detection_id']!r}"
                )
            for field in ("source_asset", "target_asset"):
                if row[field] and row[field] not in asset_ids:
                    raise ValueError(
                        f"simulations.csv:{line}: unknown {field} {row[field]!r}"
                    )

        for line, row in enumerate(tables["alerts.csv"], start=2):
            if row["simulation_id"] not in simulation_ids:
                raise ValueError(
                    f"alerts.csv:{line}: unknown simulation_id "
                    f"{row['simulation_id']!r}"
                )
            if row["detection_id"] not in detection_ids:
                raise ValueError(
                    f"alerts.csv:{line}: unknown detection_id "
                    f"{row['detection_id']!r}"
                )

        for line, row in enumerate(tables["incidents.csv"], start=2):
            if row["alert_id"] not in alert_ids:
                raise ValueError(
                    f"incidents.csv:{line}: unknown alert_id {row['alert_id']!r}"
                )

        for name, rows in tables.items():
            verify_evidence(rows, name)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1

    print(
        "validation passed: "
        f"{len(tables['assets.csv'])} assets, "
        f"{len(tables['detections.csv'])} detections, "
        f"{len(tables['simulations.csv'])} simulations, "
        f"{len(tables['alerts.csv'])} alerts, "
        f"{len(tables['incidents.csv'])} incidents"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

