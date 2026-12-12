#!/usr/bin/env bash
# Issue #10 - sections 4 and 5. Run FROM AN EXTERNAL CLIENT (not from the EC2 itself).
#   Allowed path:   ./04-network-tests.sh allowed  <EC2_PUBLIC_IP>
#   Blocked test A: ./04-network-tests.sh blocked-db  <EC2_PUBLIC_IP>
#   Blocked test B: ./04-network-tests.sh blocked-ssh <EC2_PUBLIC_IP> <AUTHORIZED_SSH_CIDR>
# Test B must be run from a machine whose public IP is OUTSIDE the authorized SSH CIDR
# (e.g. a teammate's phone hotspot). If it is inside, the script refuses to record a result.
# These tests only OBSERVE - they never change security rules. Output is plain text: sanitize before commit.
set -uo pipefail
MODE="${1:-}"; IP="${2:-}"; APP_PORT="${APP_PORT:-5000}"
[ -n "$MODE" ] && [ -n "$IP" ] || { sed -n '2,9p' "$0"; exit 2; }

stamp(){ echo "Date (UTC): $(date -u +%FT%TZ)"; echo "Client public IP: $(curl -s -m 10 https://checkip.amazonaws.com || echo unknown)"; }
tcp(){ timeout "${3:-6}" bash -c "exec 3<>/dev/tcp/$1/$2" 2>/dev/null; }

case "$MODE" in
  allowed)
    echo "### Allowed path: client -> EC2:$APP_PORT"; stamp
    echo 'Command: curl -s -o /dev/null -w "%{http_code}" --max-time 10 http://<EC2_IP>:'"$APP_PORT"'/'
    echo "Expected: HTTP 200"
    CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 10 "http://$IP:$APP_PORT/" || true)
    echo "Actual: HTTP ${CODE:-none}"
    [ "$CODE" = "200" ] && echo "Status: PASS" || { echo "Status: FAIL"; exit 1; } ;;
  blocked-db)
    echo "### Test A: client -> EC2:5432 (PostgreSQL)"; stamp
    echo "Command: timeout 6 bash -c 'exec 3<>/dev/tcp/<EC2_IP>/5432'"
    echo "Expected: connection does NOT succeed (timeout)"
    if tcp "$IP" 5432 6; then echo "Actual: connection SUCCEEDED"; echo "Status: FAIL - STOP and fix the security group / compose ports"; exit 1
    else echo "Actual: connection failed/timed out"; echo "Status: PASS"; fi ;;
  blocked-ssh)
    AUTH="${3:?pass the authorized SSH CIDR, e.g. 203.0.113.7/32}"
    echo "### Test B: unauthorized source -> EC2:22"; stamp
    MY=$(curl -s -m 10 https://checkip.amazonaws.com | tr -d '[:space:]')
    python3 - "$MY" "$AUTH" <<'PY' || { echo "Client IP is INSIDE the authorized range - this run is not a valid blocked test. Use another network."; exit 3; }
import ipaddress,sys
sys.exit(1 if ipaddress.ip_address(sys.argv[1]) in ipaddress.ip_network(sys.argv[2], strict=False) else 0)
PY
    echo "Authorized SSH range: $AUTH (client is outside it)"
    echo "Command: timeout 6 bash -c 'exec 3<>/dev/tcp/<EC2_IP>/22'"
    echo "Expected: connection does NOT succeed (timeout)"
    if tcp "$IP" 22 6; then echo "Actual: connection SUCCEEDED"; echo "Status: FAIL"; exit 1
    else echo "Actual: connection failed/timed out"; echo "Status: PASS"; fi ;;
  *) echo "Unknown mode"; exit 2 ;;
esac
