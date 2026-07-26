#!/usr/bin/env python3
"""Unit-test DET-08's decoded FIM field filter.

Wazuh's syscheck alerts are generated internally and cannot be reconstructed
from a normal one-line log alone. This test validates the custom rule's parent,
severity, path regex, and ATT&CK mapping against decoded-field fixtures. A
separate bounded live test proves the complete agent-to-indexer path.
"""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RULE_FILE = ROOT / "detections" / "wazuh" / "lab_linux_rules.xml"
FIXTURE_DIR = ROOT / "detections" / "test-fixtures"


def load_fixture(name: str) -> dict[str, object]:
    with (FIXTURE_DIR / name).open(encoding="utf-8") as handle:
        return json.load(handle)


def main() -> int:
    tree = ET.parse(RULE_FILE)
    rule = tree.find(".//rule[@id='100130']")
    if rule is None:
        raise AssertionError("custom rule 100130 not found")

    if rule.attrib.get("level") != "12":
        raise AssertionError("rule 100130 must remain at level 12")
    if rule.findtext("if_sid") != "550":
        raise AssertionError("rule 100130 must extend FIM modification rule 550")

    field = rule.find("field[@name='file']")
    if field is None or not field.text:
        raise AssertionError("rule 100130 lacks a file field filter")
    if field.attrib.get("type") != "pcre2":
        raise AssertionError("rule 100130 file filter must use PCRE2")

    mitre_ids = {element.text for element in rule.findall("./mitre/id")}
    if "T1565.001" not in mitre_ids:
        raise AssertionError("rule 100130 lacks ATT&CK T1565.001")

    pattern = re.compile(field.text)
    positive = load_fixture("det-08-positive.json")
    negative = load_fixture("det-08-negative.json")

    positive_match = (
        positive["source_rule_id"] == rule.findtext("if_sid")
        and positive["event"] == "modified"
        and bool(pattern.search(str(positive["file"])))
    )
    negative_match = (
        negative["source_rule_id"] == rule.findtext("if_sid")
        and negative["event"] == "modified"
        and bool(pattern.search(str(negative["file"])))
    )

    if not positive_match:
        raise AssertionError("positive decoded-field fixture did not match")
    if negative_match:
        raise AssertionError("negative decoded-field fixture unexpectedly matched")

    print("DET-08 positive decoded-field fixture: PASS")
    print("DET-08 negative decoded-field fixture: PASS")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, json.JSONDecodeError, ET.ParseError) as exc:
        print(f"DET-08 test failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
