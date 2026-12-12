#!/usr/bin/env bash
# Shared configuration for the AWS scripts (Issues #4 and #10).
# Contains NO secrets. Override any value by exporting it before running a script.

export AWS_DEFAULT_REGION="${AWS_DEFAULT_REGION:-us-east-1}"
export PROJECT="${PROJECT:-campus-lost-and-found}"

export AZ="${AZ:-us-east-1a}"                       # coordinate with Omar (EBS must be in the same AZ)
export VPC_CIDR="${VPC_CIDR:-10.0.0.0/16}"
export PUBLIC_CIDR="${PUBLIC_CIDR:-10.0.1.0/24}"
export PRIVATE_CIDR="${PRIVATE_CIDR:-10.0.2.0/24}"

export INSTANCE_TYPE="${INSTANCE_TYPE:-t3.small}"
export AMI_SSM_PARAM="${AMI_SSM_PARAM:-/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64}"
export KEY_NAME="${KEY_NAME:-${PROJECT}-key}"
export KEY_FILE="${KEY_FILE:-$HOME/.ssh/${KEY_NAME}.pem}"   # *.pem is already in .gitignore - never commit it
# AWS Academy Learner Lab provides this instance profile (wraps LabRole). Roles cannot be created in the lab.
export INSTANCE_PROFILE="${INSTANCE_PROFILE:-LabInstanceProfile}"

export APP_PORT="${APP_PORT:-5000}"
# Who may reach the app during the approved demo window. Tighten it if your instructor requires.
export APP_CIDR="${APP_CIDR:-0.0.0.0/0}"
# SSH is ALWAYS restricted to the administrator's own IP (/32) unless SSH_CIDR is set explicitly.
export SSH_CIDR="${SSH_CIDR:-$(curl -s -m 10 https://checkip.amazonaws.com | tr -d '[:space:]')/32}"

# Local file that stores resource IDs (not secrets). It is git-ignored - see README of this folder.
export STATE_FILE="${STATE_FILE:-$(dirname "${BASH_SOURCE[0]}")/.aws-state.env}"

tag_spec() { # tag_spec <resource-type> <Name>
  echo "ResourceType=$1,Tags=[{Key=Name,Value=${PROJECT}-$2},{Key=Project,Value=${PROJECT}}]"
}
save_state() { # save_state KEY VALUE
  touch "$STATE_FILE"; grep -v "^$1=" "$STATE_FILE" > "$STATE_FILE.tmp" || true
  echo "$1=$2" >> "$STATE_FILE.tmp"; mv "$STATE_FILE.tmp" "$STATE_FILE"
}
load_state() { [ -f "$STATE_FILE" ] && source "$STATE_FILE" || true; }
