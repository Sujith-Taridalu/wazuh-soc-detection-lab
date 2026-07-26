#!/usr/bin/env python3
"""Generate deterministic portfolio metrics from source-of-truth CSV records."""

from __future__ import annotations

import argparse
import csv
import statistics
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORT = ROOT / "reports" / "metrics-summary.md"


def read_rows(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def number(value: float, digits: int = 2) -> str:
    rendered = f"{value:.{digits}f}"
    return rendered.rstrip("0").rstrip(".")


def render() -> str:
    detections = read_rows("detections.csv")
    simulations = read_rows("simulations.csv")
    alerts = read_rows("alerts.csv")
    incidents = read_rows("incidents.csv")

    validated = [row for row in detections if row["status"] == "validated"]
    passed = [row for row in simulations if row["status"] == "passed"]
    failed = [row for row in simulations if row["status"] == "failed"]
    cleanup = [
        row for row in simulations if row["cleanup_verified"].lower() == "true"
    ]

    human_triage = [
        row for row in alerts if not row["disposition"].startswith("Automated ")
    ]
    automated_responses = [
        row for row in alerts if row["disposition"].startswith("Automated ")
    ]
    triage_seconds = [int(row["triage_seconds"]) for row in human_triage]
    latencies = [
        (parse_time(row["alert_time"]) - parse_time(row["event_time"])).total_seconds()
        for row in alerts
    ]
    attack_ids = {
        attack_id
        for row in validated
        for attack_id in row["attack_technique"].split("|")
        if attack_id and attack_id != "environment-specific"
    }
    data_sources = {row["data_source"] for row in validated}
    update_date = max(parse_time(row["alert_time"]) for row in alerts).date()

    lines = [
        "# Reproducible Lab Metrics",
        "",
        f"Generated from version-controlled CSV records through {update_date.isoformat()}.",
        "",
        "| Metric | Result |",
        "|---|---:|",
        f"| Detection catalog entries | {len(detections)} |",
        f"| Validated custom detections | {len(validated)} |",
        f"| Distinct ATT&CK technique IDs in validated detections | {len(attack_ids)} |",
        f"| Distinct validated data-source profiles | {len(data_sources)} |",
        f"| Executed simulation/control cases | {len(simulations)} |",
        f"| Passed cases | {len(passed)} |",
        f"| Failed cases retained for analysis | {len(failed)} |",
        f"| Case pass rate | {number(100 * len(passed) / len(simulations), 1)}% |",
        f"| Cleanup verified | {len(cleanup)}/{len(simulations)} |",
        f"| Indexed custom-alert records | {len(alerts)} |",
        f"| Closed simulated incident records | {len(incidents)} |",
        f"| Stateful automated-response validations | {len(automated_responses)} |",
        (
            "| Approximate event-to-alert interval, median | "
            f"{number(statistics.median(latencies))} seconds |"
        ),
        (
            "| Approximate event-to-alert interval, range | "
            f"{number(min(latencies))}–{number(max(latencies))} seconds |"
        ),
        (
            "| Human recorded triage duration, median | "
            f"{number(statistics.median(triage_seconds), 1)} seconds |"
        ),
        (
            "| Human recorded triage duration, range | "
            f"{min(triage_seconds)}–{max(triage_seconds)} seconds |"
        ),
        "",
        "## Interpretation limits",
        "",
        "- These are controlled single-node lab results, not production SLAs.",
        "- Source event timestamps have one-second precision, so detection latency is approximate.",
        "- Triage durations measure these scripted simulations and are not an MTTR reduction claim.",
        "- The failed unpaced SSH regression remains in the denominator.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if reports/metrics-summary.md differs from generated output",
    )
    args = parser.parse_args()
    generated = render()

    if not args.check:
        print(generated, end="")
        return 0

    if not REPORT.is_file():
        print(f"metrics check failed: missing {REPORT.relative_to(ROOT)}", file=sys.stderr)
        return 1
    current = REPORT.read_text(encoding="utf-8")
    if current != generated:
        print(
            "metrics check failed: reports/metrics-summary.md is stale; "
            "run python3 scripts/generate_metrics.py",
            file=sys.stderr,
        )
        return 1
    print("metrics check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
