#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOGTEST="${WAZUH_LOGTEST:-/var/ossec/bin/wazuh-logtest}"
POSITIVE="${ROOT}/detections/test-fixtures/det-01-positive.log"
NEGATIVE="${ROOT}/detections/test-fixtures/det-01-negative.log"

if [[ ! -x "${LOGTEST}" ]]; then
  echo "wazuh-logtest not found at ${LOGTEST}" >&2
  exit 1
fi

positive_output="$(timeout 20 "${LOGTEST}" < "${POSITIVE}" 2>&1)"
negative_output="$(timeout 20 "${LOGTEST}" < "${NEGATIVE}" 2>&1)"

if ! grep -q "id: '100100'" <<<"${positive_output}"; then
  echo "DET-01 positive fixture did not trigger custom rule 100100" >&2
  exit 1
fi

if grep -q "id: '100100'" <<<"${negative_output}"; then
  echo "DET-01 negative fixture unexpectedly triggered custom rule 100100" >&2
  exit 1
fi

printf 'DET-01 positive fixture: PASS (rule 100100 observed)\n'
printf 'DET-01 negative fixture: PASS (rule 100100 absent)\n'
