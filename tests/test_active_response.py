#!/usr/bin/env python3
"""Unit tests for the allowlist and rollback helpers."""

from __future__ import annotations

import importlib.util
import json
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "active-response" / "lab_stateful_response.py"
SPEC = importlib.util.spec_from_file_location("lab_stateful_response", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def sample_alert() -> dict[str, object]:
    return {
        "rule": {"id": "100100"},
        "agent": {
            "name": "linux-endpoint-01",
            "labels": {"data_classification": "lab-only"},
        },
        "data": {
            "srcip": "192.168.90.132",
            "srcuser": "lab-det01-invalid",
        },
    }


def main() -> int:
    alert = sample_alert()
    assert MODULE.allowed(alert)

    wrong_user = sample_alert()
    wrong_user["data"]["srcuser"] = "real-user"
    assert not MODULE.allowed(wrong_user)

    wrong_rule = sample_alert()
    wrong_rule["rule"]["id"] = "999999"
    assert not MODULE.allowed(wrong_rule)

    wrong_classification = sample_alert()
    wrong_classification["agent"]["labels"]["data_classification"] = "production"
    assert not MODULE.allowed(wrong_classification)

    with tempfile.TemporaryDirectory() as directory:
        MODULE.STATE_FILE = Path(directory) / "state.json"
        MODULE.write_state(alert)
        state = json.loads(MODULE.STATE_FILE.read_text(encoding="utf-8"))
        assert state["status"] == "active"
        assert state["rule_id"] == "100100"
        assert state["srcuser"] == "lab-det01-invalid"
        MODULE.remove_state()
        assert not MODULE.STATE_FILE.exists()
        MODULE.remove_state()

    print("active-response allowlist tests: PASS")
    print("active-response add/delete rollback helpers: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
