#!/usr/bin/env python3
"""Stateful, allowlisted Wazuh Active Response for safe lab validation.

The response creates a short-lived marker for the synthetic DET-01 scenario
and removes it when Wazuh sends the timeout-driven delete action. It does not
change firewall, account, or endpoint availability.
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


LOG_FILE = Path("/var/ossec/logs/active-responses.log")
STATE_FILE = Path("/var/ossec/active-response/lab-det01-response.json")
EXPECTED_RULE = "100100"
EXPECTED_USER = "lab-det01-invalid"
EXPECTED_CLASSIFICATION = "lab-only"


def log(message: str) -> None:
    timestamp = datetime.now(timezone.utc).isoformat()
    with LOG_FILE.open("a", encoding="utf-8") as handle:
        handle.write(f"{timestamp} lab_stateful_response: {message}\n")


def alert_from(message: dict[str, Any]) -> dict[str, Any]:
    parameters = message.get("parameters")
    if not isinstance(parameters, dict):
        return {}
    alert = parameters.get("alert")
    return alert if isinstance(alert, dict) else {}


def allowed(alert: dict[str, Any]) -> bool:
    rule = alert.get("rule", {})
    data = alert.get("data", {})
    labels = alert.get("agent", {}).get("labels", {})
    return (
        str(rule.get("id")) == EXPECTED_RULE
        and data.get("srcuser") == EXPECTED_USER
        and labels.get("data_classification") == EXPECTED_CLASSIFICATION
    )


def keys_for(alert: dict[str, Any]) -> list[str]:
    return [
        str(alert["rule"]["id"]),
        str(alert.get("data", {}).get("srcip", "unknown")),
        str(alert.get("data", {}).get("srcuser", "unknown")),
    ]


def write_state(alert: dict[str, Any]) -> None:
    state = {
        "status": "active",
        "rule_id": str(alert["rule"]["id"]),
        "agent": alert.get("agent", {}).get("name"),
        "srcip": alert.get("data", {}).get("srcip"),
        "srcuser": alert.get("data", {}).get("srcuser"),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    temporary = STATE_FILE.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(state, handle, sort_keys=True)
        handle.write("\n")
    os.chmod(temporary, 0o640)
    os.replace(temporary, STATE_FILE)


def remove_state() -> None:
    try:
        STATE_FILE.unlink()
    except FileNotFoundError:
        pass


def read_json_line() -> dict[str, Any]:
    line = sys.stdin.readline()
    if not line:
        raise ValueError("missing JSON message")
    value = json.loads(line)
    if not isinstance(value, dict):
        raise ValueError("JSON message is not an object")
    return value


def main() -> int:
    try:
        message = read_json_line()
        command = message.get("command")
        alert = alert_from(message)

        if command == "add":
            if not allowed(alert):
                log("refused non-allowlisted alert")
                return 0

            check_message = {
                "version": 1,
                "origin": {
                    "name": "lab_stateful_response.py",
                    "module": "active-response",
                },
                "command": "check_keys",
                "parameters": {"keys": keys_for(alert)},
            }
            print(json.dumps(check_message, separators=(",", ":")), flush=True)

            response = read_json_line()
            if response.get("command") == "abort":
                log("aborted duplicate add")
                return 0
            if response.get("command") != "continue":
                raise ValueError("invalid check_keys response")

            write_state(alert)
            log(
                "add "
                f"rule={alert['rule']['id']} "
                f"srcip={alert.get('data', {}).get('srcip', 'unknown')}"
            )
            return 0

        if command == "delete":
            remove_state()
            log("delete rollback=complete")
            return 0

        raise ValueError(f"unsupported command: {command!r}")
    except (KeyError, OSError, TypeError, ValueError, json.JSONDecodeError) as exc:
        try:
            log(f"error={type(exc).__name__}")
        except OSError:
            pass
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
