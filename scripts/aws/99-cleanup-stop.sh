#!/usr/bin/env bash
# Stop the instance when you are not working (saves credits). Does NOT delete anything.
set -euo pipefail
source "$(dirname "$0")/config.sh"; load_state
aws ec2 stop-instances --instance-ids "${INSTANCE_ID:?}" --query 'StoppingInstances[0].CurrentState.Name' --output text
