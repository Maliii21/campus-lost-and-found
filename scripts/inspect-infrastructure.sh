#!/usr/bin/env bash
# Issues #7 and #13 - Read-only AWS infrastructure inspection.
# Requires Bash, AWS CLI v2 and authorized AWS credentials.
# Usage: bash inspect-infrastructure.sh REGION INSTANCE_ID VOLUME_ID BUCKET_NAME

set -Eeuo pipefail

fail() {
    echo "ERROR: $*" >&2
    exit 1
}

trap 'echo "ERROR: Inspection failed at line $LINENO." >&2' ERR

# Validate required inputs.
[[ $# -eq 4 ]] || fail "Usage: $0 REGION INSTANCE_ID VOLUME_ID BUCKET_NAME"

REGION="$1"
INSTANCE_ID="$2"
VOLUME_ID="$3"
BUCKET_NAME="$4"

[[ "$REGION" =~ ^[a-z]{2}(-[a-z]+)+-[0-9]+$ ]] || fail "Invalid region."
[[ "$INSTANCE_ID" =~ ^i-[0-9a-f]{8}([0-9a-f]{9})?$ ]] || fail "Invalid instance ID."
[[ "$VOLUME_ID" =~ ^vol-[0-9a-f]{8}([0-9a-f]{9})?$ ]] || fail "Invalid volume ID."
[[ "$BUCKET_NAME" =~ ^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$ ]] || fail "Invalid bucket name."

command -v aws >/dev/null 2>&1 || fail "AWS CLI is not installed."

# Use the active AWS credential provider.
aws_read() {
    aws "$@" --region "$REGION" --no-cli-pager
}

echo "=== AWS Infrastructure Inspection ==="
date -u '+Timestamp: %Y-%m-%d %H:%M:%S UTC'
echo "Region: $REGION"

echo
echo "=== AWS Identity Verification ==="
aws_read sts get-caller-identity --output json >/dev/null
echo "PASS: AWS identity verified."

echo
echo "=== EC2 Instance ==="
aws_read ec2 describe-instances \
    --instance-ids "$INSTANCE_ID" \
    --query 'Reservations[].Instances[].{ID:InstanceId,Type:InstanceType,State:State.Name,AZ:Placement.AvailabilityZone}' \
    --output table

# Discover networking resources from the selected instance.
VPC_ID=$(aws_read ec2 describe-instances \
    --instance-ids "$INSTANCE_ID" \
    --query 'Reservations[0].Instances[0].VpcId' \
    --output text)

[[ -n "$VPC_ID" && "$VPC_ID" != "None" ]] || fail "VPC not found."

echo
echo "=== VPC ==="
aws_read ec2 describe-vpcs \
    --vpc-ids "$VPC_ID" \
    --query 'Vpcs[].{ID:VpcId,CIDR:CidrBlock,State:State}' \
    --output table

echo
echo "=== Subnets ==="
aws_read ec2 describe-subnets \
    --filters "Name=vpc-id,Values=$VPC_ID" \
    --query 'Subnets[].{ID:SubnetId,CIDR:CidrBlock,PublicIP:MapPublicIpOnLaunch}' \
    --output table

echo
echo "=== Security Groups ==="
aws_read ec2 describe-security-groups \
    --filters "Name=vpc-id,Values=$VPC_ID" \
    --query 'SecurityGroups[].{ID:GroupId,Name:GroupName,Inbound:IpPermissions[].{Protocol:IpProtocol,From:FromPort,To:ToPort}}' \
    --output json

echo
echo "=== EBS Volume ==="
aws_read ec2 describe-volumes \
    --volume-ids "$VOLUME_ID" \
    --query 'Volumes[].{ID:VolumeId,Size:Size,Type:VolumeType,State:State,Encrypted:Encrypted,AttachedTo:Attachments[0].InstanceId}' \
    --output table

echo
echo "=== EBS Snapshots ==="
aws_read ec2 describe-snapshots \
    --owner-ids self \
    --filters "Name=volume-id,Values=$VOLUME_ID" \
    --query 'Snapshots[].{ID:SnapshotId,State:State,Progress:Progress,Size:VolumeSize,Encrypted:Encrypted}' \
    --output table

echo
echo "=== S3 Versioning ==="
aws_read s3api get-bucket-versioning \
    --bucket "$BUCKET_NAME"

echo
echo "=== S3 Public Access Block ==="
aws_read s3api get-public-access-block \
    --bucket "$BUCKET_NAME"

echo
echo "=== S3 Object Versions ==="
aws_read s3api list-object-versions \
    --bucket "$BUCKET_NAME" \
    --query 'Versions[].{Key:Key,Latest:IsLatest,Size:Size}' \
    --output table

echo
echo "SUCCESS: All inspection commands completed."
echo "No AWS resources were modified."