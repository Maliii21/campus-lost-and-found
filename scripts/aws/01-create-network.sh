#!/usr/bin/env bash
# Issue #4 - sections 2, 3, 4: VPC, subnets, IGW, route tables, security group.
# Re-runnable: it skips anything already recorded in the state file.
set -euo pipefail
source "$(dirname "$0")/config.sh"; load_state

echo "Region: $AWS_DEFAULT_REGION | AZ: $AZ | SSH allowed from: $SSH_CIDR | App allowed from: $APP_CIDR"
aws sts get-caller-identity --query Account --output text >/dev/null   # fails fast if lab credentials expired

# ---- VPC -------------------------------------------------------------------
if [ -z "${VPC_ID:-}" ]; then
  VPC_ID=$(aws ec2 create-vpc --cidr-block "$VPC_CIDR" \
    --tag-specifications "$(tag_spec vpc vpc)" --query Vpc.VpcId --output text)
  aws ec2 wait vpc-available --vpc-ids "$VPC_ID"
  aws ec2 modify-vpc-attribute --vpc-id "$VPC_ID" --enable-dns-support  '{"Value":true}'
  aws ec2 modify-vpc-attribute --vpc-id "$VPC_ID" --enable-dns-hostnames '{"Value":true}'
  save_state VPC_ID "$VPC_ID"
fi
echo "VPC: $VPC_ID"

# ---- Subnets ---------------------------------------------------------------
if [ -z "${PUBLIC_SUBNET_ID:-}" ]; then
  PUBLIC_SUBNET_ID=$(aws ec2 create-subnet --vpc-id "$VPC_ID" --cidr-block "$PUBLIC_CIDR" \
    --availability-zone "$AZ" --tag-specifications "$(tag_spec subnet public-subnet)" \
    --query Subnet.SubnetId --output text)
  aws ec2 modify-subnet-attribute --subnet-id "$PUBLIC_SUBNET_ID" --map-public-ip-on-launch
  save_state PUBLIC_SUBNET_ID "$PUBLIC_SUBNET_ID"
fi
if [ -z "${PRIVATE_SUBNET_ID:-}" ]; then
  PRIVATE_SUBNET_ID=$(aws ec2 create-subnet --vpc-id "$VPC_ID" --cidr-block "$PRIVATE_CIDR" \
    --availability-zone "$AZ" --tag-specifications "$(tag_spec subnet private-subnet)" \
    --query Subnet.SubnetId --output text)
  save_state PRIVATE_SUBNET_ID "$PRIVATE_SUBNET_ID"
fi
echo "Public subnet: $PUBLIC_SUBNET_ID | Private subnet: $PRIVATE_SUBNET_ID"

# ---- Internet Gateway ------------------------------------------------------
if [ -z "${IGW_ID:-}" ]; then
  IGW_ID=$(aws ec2 create-internet-gateway --tag-specifications "$(tag_spec internet-gateway igw)" \
    --query InternetGateway.InternetGatewayId --output text)
  aws ec2 attach-internet-gateway --internet-gateway-id "$IGW_ID" --vpc-id "$VPC_ID"
  save_state IGW_ID "$IGW_ID"
fi
echo "IGW: $IGW_ID"

# ---- Route tables ----------------------------------------------------------
if [ -z "${PUBLIC_RT_ID:-}" ]; then
  PUBLIC_RT_ID=$(aws ec2 create-route-table --vpc-id "$VPC_ID" \
    --tag-specifications "$(tag_spec route-table public-rt)" --query RouteTable.RouteTableId --output text)
  aws ec2 create-route --route-table-id "$PUBLIC_RT_ID" --destination-cidr-block 0.0.0.0/0 --gateway-id "$IGW_ID" >/dev/null
  aws ec2 associate-route-table --route-table-id "$PUBLIC_RT_ID" --subnet-id "$PUBLIC_SUBNET_ID" >/dev/null
  save_state PUBLIC_RT_ID "$PUBLIC_RT_ID"
fi
if [ -z "${PRIVATE_RT_ID:-}" ]; then
  PRIVATE_RT_ID=$(aws ec2 create-route-table --vpc-id "$VPC_ID" \
    --tag-specifications "$(tag_spec route-table private-rt)" --query RouteTable.RouteTableId --output text)
  # Intentionally NO default route and NO NAT Gateway (cost + isolation).
  aws ec2 associate-route-table --route-table-id "$PRIVATE_RT_ID" --subnet-id "$PRIVATE_SUBNET_ID" >/dev/null
  save_state PRIVATE_RT_ID "$PRIVATE_RT_ID"
fi
echo "Public RT: $PUBLIC_RT_ID | Private RT: $PRIVATE_RT_ID"

# ---- Security group --------------------------------------------------------
if [ -z "${APP_SG_ID:-}" ]; then
  APP_SG_ID=$(aws ec2 create-security-group --group-name "${PROJECT}-app-sg" \
    --description "Campus Lost-and-Found app: HTTPS proxy + admin SSH" --vpc-id "$VPC_ID" \
    --tag-specifications "$(tag_spec security-group app-sg)" --query GroupId --output text)
  aws ec2 authorize-security-group-ingress --group-id "$APP_SG_ID" --protocol tcp --port 22 --cidr "$SSH_CIDR" >/dev/null
  # No rule for 5432: PostgreSQL is only reachable over the Docker Compose network.
  # Outbound: default allow-all is kept (OS/Docker packages, Docker Hub, S3). Justified in docs/aws/security-groups.md
  save_state APP_SG_ID "$APP_SG_ID"
fi
for port in 80 443; do
  rule_count=$(aws ec2 describe-security-groups --group-ids "$APP_SG_ID" \
    --query "length(IpPermissions[?IpProtocol=='tcp' && FromPort==\`${port}\` && ToPort==\`${port}\`])" \
    --output text)
  if [ "$rule_count" = "0" ]; then
    aws ec2 authorize-security-group-ingress --group-id "$APP_SG_ID" \
      --protocol tcp --port "$port" --cidr "$APP_CIDR" >/dev/null
  fi
done
echo "Security group: $APP_SG_ID"
echo "Done. IDs saved in $STATE_FILE"
