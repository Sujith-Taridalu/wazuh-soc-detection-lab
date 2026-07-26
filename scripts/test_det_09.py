#!/usr/bin/env python3
"""Unit-test DET-09's decoded FIM field filter and privacy control."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RULE_FILE = ROOT / "detections" / "wazuh" / "lab_linux_rules.xml"
AGENT_CONFIG = ROOT / "config" / "agent.conf"
FIXTURE_DIR = ROOT / "detections" / "test-fixtures"


def load_fixture(name: str) -> dict[str, object]:
    with (FIXTURE_DIR / name).open(encoding="utf-8") as handle:
        return json.load(handle)


def main() -> int:
    rules = ET.parse(RULE_FILE)
    rule = rules.find(".//rule[@id='100140']")
    if rule is None:
        raise AssertionError("custom rule 100140 not found")
    if rule.attrib.get("level") != "13":
        raise AssertionError("rule 100140 must remain at level 13")

    parents = {item.strip() for item in (rule.findtext("if_sid") or "").split(",")}
    if parents != {"550", "554"}:
        raise AssertionError("rule 100140 must cover modified and newly added files")

    field = rule.find("field[@name='file']")
    if field is None or not field.text or field.attrib.get("type") != "pcre2":
        raise AssertionError("rule 100140 lacks its PCRE2 file filter")
    pattern = re.compile(field.text)

    mitre_ids = {element.text for element in rule.findall("./mitre/id")}
    if "T1098.004" not in mitre_ids:
        raise AssertionError("rule 100140 lacks ATT&CK T1098.004")

    agent_config = ET.parse(AGENT_CONFIG)
    nodiff = {
        element.text for element in agent_config.findall(".//syscheck/nodiff")
    }
    protected_path = "/home/socagent/.ssh/authorized_keys"
    if protected_path not in nodiff:
        raise AssertionError("authorized_keys content is not protected by nodiff")

    positive = load_fixture("det-09-positive.json")
    negative = load_fixture("det-09-negative.json")
    positive_match = (
        positive["source_rule_id"] in parents
        and positive["event"] in {"modified", "added"}
        and bool(pattern.search(str(positive["file"])))
    )
    negative_match = (
        negative["source_rule_id"] in parents
        and negative["event"] in {"modified", "added"}
        and bool(pattern.search(str(negative["file"])))
    )

    if not positive_match:
        raise AssertionError("positive decoded-field fixture did not match")
    if negative_match:
        raise AssertionError("negative decoded-field fixture unexpectedly matched")

    print("DET-09 positive decoded-field fixture: PASS")
    print("DET-09 negative decoded-field fixture: PASS")
    print("DET-09 authorized_keys nodiff privacy control: PASS")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, json.JSONDecodeError, ET.ParseError) as exc:
        print(f"DET-09 test failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
