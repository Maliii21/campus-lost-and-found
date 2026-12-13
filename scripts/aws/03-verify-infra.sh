#!/usr/bin/env bash
# Issue #10 - sections 1 and 3 (read-only review). Prints PASS/FAIL per check.
# Redirect to a file and sanitize before committing: ./03-verify-infra.sh | tee infra-verification.txt
set -uo pipefail
source "$(dirname "$0")/config.sh"; load_state
: "${VPC_ID:?}"; : "${INSTANCE_ID:?}"
pass(){ echo "PASS - $1"; }; fail(){ echo "FAIL - $1"; FAILED=1; }; FAILED=0
q(){ aws "$@" --output text; }

echo "== Instance =="
q ec2 describe-instances --instance-ids "$INSTANCE_ID" \
  --query 'Reservations[0].Instances[0].[InstanceId,InstanceType,ImageId,Placement.AvailabilityZone,SubnetId,State.Name,IamInstanceProfile.Arn]'
q ec2 describe-instance-status --instance-ids "$INSTANCE_ID" --query 'InstanceStatuses[0].[InstanceStatus.Status,SystemStatus.Status]'
[ "$(q ec2 describe-instances --instance-ids "$INSTANCE_ID" --query 'Reservations[0].Instances[0].SubnetId')" = "$PUBLIC_SUBNET_ID" ] && pass "instance is in the public subnet" || fail "instance not in public subnet"
[ "$(q ec2 describe-instances --instance-ids "$INSTANCE_ID" --query 'Reservations[0].Instances[0].InstanceType')" = "$INSTANCE_TYPE" ] && pass "instance type is $INSTANCE_TYPE" || fail "unexpected instance type"
[ "$(q ec2 describe-instances --instance-ids "$INSTANCE_ID" --query 'Reservations[0].Instances[0].IamInstanceProfile.Arn')" != "None" ] && pass "IAM instance profile attached" || fail "no instance profile attached"

echo; echo "== VPC / subnets =="
[ "$(q ec2 describe-vpcs --vpc-ids "$VPC_ID" --query 'Vpcs[0].CidrBlock')" = "$VPC_CIDR" ] && pass "VPC CIDR $VPC_CIDR" || fail "VPC CIDR mismatch"
q ec2 describe-subnets --filters "Name=vpc-id,Values=$VPC_ID" --query 'Subnets[].[SubnetId,CidrBlock,AvailabilityZone,MapPublicIpOnLaunch]'
q ec2 describe-internet-gateways --filters "Name=attachment.vpc-id,Values=$VPC_ID" --query 'InternetGateways[].InternetGatewayId' | grep -q igw- && pass "IGW attached" || fail "no IGW attached"

echo; echo "== Route tables =="
PUB_ROUTES=$(q ec2 describe-route-tables --route-table-ids "$PUBLIC_RT_ID" --query 'RouteTables[0].Routes[].[DestinationCidrBlock,GatewayId]')
PRIV_ROUTES=$(q ec2 describe-route-tables --route-table-ids "$PRIVATE_RT_ID" --query 'RouteTables[0].Routes[].[DestinationCidrBlock,GatewayId,NatGatewayId]')
echo "public:";  echo "$PUB_ROUTES"; echo "private:"; echo "$PRIV_ROUTES"
echo "$PUB_ROUTES"  | grep -q "0.0.0.0/0.*igw-" && pass "public RT has 0.0.0.0/0 -> IGW" || fail "public RT lacks IGW default route"
echo "$PRIV_ROUTES" | grep -Eq "igw-|nat-" && fail "private RT has IGW/NAT route" || pass "private RT has no IGW/NAT route"
[ -z "$(q ec2 describe-nat-gateways --filter "Name=vpc-id,Values=$VPC_ID" "Name=state,Values=available,pending" --query 'NatGateways[].NatGatewayId')" ] && pass "no NAT Gateway in VPC" || fail "NAT Gateway exists (cost!)"

echo; echo "== Security group inbound rules =="
q ec2 describe-security-groups --group-ids "$APP_SG_ID" \
  --query 'SecurityGroups[0].IpPermissions[].[IpProtocol,FromPort,ToPort,IpRanges[].CidrIp]'
RULES=$(q ec2 describe-security-groups --group-ids "$APP_SG_ID" --query 'SecurityGroups[0].IpPermissions[].[FromPort,ToPort]')
echo "$RULES" | awk '$1<=5432 && $2>=5432 {f=1} END{exit f}' && pass "no inbound rule covers 5432" || fail "an inbound rule covers PostgreSQL 5432"
SSH_RANGES=$(q ec2 describe-security-groups --group-ids "$APP_SG_ID" --query 'SecurityGroups[0].IpPermissions[?FromPort==`22`].IpRanges[].CidrIp')
echo "$SSH_RANGES" | grep -q "0.0.0.0/0" && fail "SSH open to the world" || pass "SSH not open to 0.0.0.0/0 ($SSH_RANGES)"

echo; echo "== Other chargeable leftovers =="
echo "Elastic IPs:"; q ec2 describe-addresses --query 'Addresses[].PublicIp'
exit $FAILED
