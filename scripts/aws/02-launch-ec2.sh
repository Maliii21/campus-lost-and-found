#!/usr/bin/env bash
# Issue #4 - section 5: launch the EC2 instance in the public subnet.
set -euo pipefail
source "$(dirname "$0")/config.sh"; load_state
: "${PUBLIC_SUBNET_ID:?run 01-create-network.sh first}"; : "${APP_SG_ID:?run 01-create-network.sh first}"

if [ -n "${INSTANCE_ID:-}" ]; then echo "Instance already recorded: $INSTANCE_ID"; exit 0; fi

# Key pair (private key is written once, outside the repo, mode 600)
if ! aws ec2 describe-key-pairs --key-names "$KEY_NAME" >/dev/null 2>&1; then
  mkdir -p "$(dirname "$KEY_FILE")"
  aws ec2 create-key-pair --key-name "$KEY_NAME" --query KeyMaterial --output text > "$KEY_FILE"
  chmod 600 "$KEY_FILE"
  echo "Created key pair $KEY_NAME -> $KEY_FILE (NEVER commit this file)"
fi

AMI_ID=$(aws ssm get-parameter --name "$AMI_SSM_PARAM" --query Parameter.Value --output text)
echo "AMI: $AMI_ID"; save_state AMI_ID "$AMI_ID"

INSTANCE_ID=$(aws ec2 run-instances \
  --image-id "$AMI_ID" --instance-type "$INSTANCE_TYPE" --key-name "$KEY_NAME" \
  --subnet-id "$PUBLIC_SUBNET_ID" --security-group-ids "$APP_SG_ID" --associate-public-ip-address \
  --iam-instance-profile "Name=$INSTANCE_PROFILE" \
  --metadata-options "HttpTokens=required,HttpEndpoint=enabled" \
  --block-device-mappings 'DeviceName=/dev/xvda,Ebs={VolumeSize=8,VolumeType=gp3}' \
  --tag-specifications "$(tag_spec instance app-server)" "$(tag_spec volume root-volume)" \
  --query 'Instances[0].InstanceId' --output text)
save_state INSTANCE_ID "$INSTANCE_ID"
echo "Launched $INSTANCE_ID - waiting for running + status checks (2-3 min)..."
aws ec2 wait instance-running --instance-ids "$INSTANCE_ID"
aws ec2 wait instance-status-ok --instance-ids "$INSTANCE_ID"
"$(dirname "$0")/get-public-ip.sh"
echo "Next: ssh -i $KEY_FILE ec2-user@<IP>  then run scripts/aws/bootstrap.sh"
