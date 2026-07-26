#!/usr/bin/env bash
set -euo pipefail

PASSWORD_ARCHIVE="${PASSWORD_ARCHIVE:-/root/wazuh-install-files.tar}"
PASSWORD_MEMBER="wazuh-install-files/wazuh-passwords.txt"

if [[ "${EUID}" -ne 0 ]]; then
  echo "run as root so the protected credential archive can be read" >&2
  exit 1
fi

for service in wazuh-indexer wazuh-manager filebeat wazuh-dashboard; do
  state="$(systemctl is-active "${service}")"
  printf 'service.%s=%s\n' "${service}" "${state}"
  [[ "${state}" == "active" ]]
done

printf 'failed_units=%s\n' "$(systemctl --failed --no-legend | sed '/^[[:space:]]*$/d' | wc -l)"

for package in wazuh-indexer wazuh-manager filebeat wazuh-dashboard; do
  version="$(dpkg-query -W -f='${Version}' "${package}")"
  printf 'package.%s=%s\n' "${package}" "${version}"
done

passwords="$(tar -Oxf "${PASSWORD_ARCHIVE}" "${PASSWORD_MEMBER}")"

admin_password="$(
  awk -F"'" \
    '/indexer_username: .admin./ {getline; print $2; exit}' \
    <<<"${passwords}"
)"

api_username="$(
  awk -F"'" \
    '/api_username: .wazuh-wui./ {print $2; exit}' \
    <<<"${passwords}"
)"
api_password="$(
  awk -F"'" \
    '/api_username: .wazuh-wui./ {getline; print $2; exit}' \
    <<<"${passwords}"
)"

if [[ -z "${admin_password}" || -z "${api_username}" || -z "${api_password}" ]]; then
  echo "could not extract required generated credentials" >&2
  exit 1
fi

cluster_json="$(
  curl -fsSk \
    -u "admin:${admin_password}" \
    "https://127.0.0.1:9200/_cluster/health"
)"

CLUSTER_JSON="${cluster_json}" python3 - <<'PY'
import json
import os

data = json.loads(os.environ["CLUSTER_JSON"])
print(f"indexer.cluster={data['cluster_name']}")
print(f"indexer.status={data['status']}")
print(f"indexer.nodes={data['number_of_nodes']}")
print(f"indexer.data_nodes={data['number_of_data_nodes']}")
print(f"indexer.active_shards={data['active_shards']}")
PY

token="$(
  curl -fsSk \
    -u "${api_username}:${api_password}" \
    -X POST \
    "https://127.0.0.1:55000/security/user/authenticate?raw=true"
)"

api_json="$(
  curl -fsSk \
    -H "Authorization: Bearer ${token}" \
    "https://127.0.0.1:55000/"
)"

API_JSON="${api_json}" python3 - <<'PY'
import json
import os

data = json.loads(os.environ["API_JSON"])["data"]
print(f"api.title={data['title']}")
print(f"api.api_version={data['api_version']}")
print(f"api.revision={data['revision']}")
print(f"api.license_name={data['license_name']}")
PY

dashboard_code="$(
  curl -sk \
    -o /dev/null \
    -w '%{http_code}' \
    "https://127.0.0.1:443/"
)"
printf 'dashboard.http_code=%s\n' "${dashboard_code}"
[[ "${dashboard_code}" =~ ^(200|302)$ ]]

printf 'filesystem.root=%s\n' "$(df -h / | awk 'NR==2 {print $2 "," $3 "," $4 "," $5}')"
printf 'validation=passed\n'

