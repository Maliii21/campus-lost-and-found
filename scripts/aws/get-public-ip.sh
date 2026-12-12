#!/usr/bin/env bash
# Prints the CURRENT public IP (it changes after every stop/start - no Elastic IP is used, to save cost).
set -euo pipefail
source "$(dirname "$0")/config.sh"; load_state
: "${INSTANCE_ID:?no instance recorded}"
IP=$(aws ec2 describe-instances --instance-ids "$INSTANCE_ID" \
  --query 'Reservations[0].Instances[0].PublicIpAddress' --output text)
echo "Public IP : $IP"
echo "App URL   : http://$IP:$APP_PORT"
