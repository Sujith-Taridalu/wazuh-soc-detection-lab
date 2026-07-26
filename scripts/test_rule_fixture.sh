#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 3 ]]; then
  echo "usage: $0 <rule-id> <positive-fixture> <negative-fixture>" >&2
  exit 2
fi

rule_id="$1"
positive="$2"
negative="$3"
logtest="${WAZUH_LOGTEST:-/var/ossec/bin/wazuh-logtest}"

for required in "${logtest}" "${positive}" "${negative}"; do
  if [[ ! -e "${required}" ]]; then
    echo "missing required path: ${required}" >&2
    exit 2
  fi
done

positive_output="$(timeout 20 "${logtest}" < "${positive}" 2>&1)"
negative_output="$(timeout 20 "${logtest}" < "${negative}" 2>&1)"

if ! grep -Eq "id: '${rule_id}'|\"id\":\"${rule_id}\"" <<<"${positive_output}"; then
  echo "positive fixture did not trigger custom rule ${rule_id}" >&2
  exit 1
fi

if grep -Eq "id: '${rule_id}'|\"id\":\"${rule_id}\"" <<<"${negative_output}"; then
  echo "negative fixture unexpectedly triggered custom rule ${rule_id}" >&2
  exit 1
fi

echo "rule ${rule_id} positive fixture: PASS"
echo "rule ${rule_id} negative fixture: PASS"
