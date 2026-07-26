#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "usage: $0 <lab-endpoint-ip>" >&2
  exit 2
fi

target_ip="$1"
attempt_count=8
invalid_user="lab-det01-invalid"
temp_dir="$(mktemp -d /tmp/wazuh-det01.XXXXXX)"

cleanup() {
  rm -rf -- "${temp_dir}"
}
trap cleanup EXIT

ssh-keygen -q -t ed25519 -N "" -f "${temp_dir}/simulation_key"

started_at="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
for ((attempt = 1; attempt <= attempt_count; attempt++)); do
  timeout 5 ssh \
    -i "${temp_dir}/simulation_key" \
    -o BatchMode=yes \
    -o ConnectTimeout=3 \
    -o IdentitiesOnly=yes \
    -o KbdInteractiveAuthentication=no \
    -o PasswordAuthentication=no \
    -o StrictHostKeyChecking=no \
    -o UserKnownHostsFile=/dev/null \
    "${invalid_user}@${target_ip}" true >/dev/null 2>&1 || true
  sleep 0.25
done
finished_at="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

printf 'simulation=DET-01\n'
printf 'target=%s\n' "${target_ip}"
printf 'invalid_user=%s\n' "${invalid_user}"
printf 'attempts=%s\n' "${attempt_count}"
printf 'started_at=%s\n' "${started_at}"
printf 'finished_at=%s\n' "${finished_at}"
