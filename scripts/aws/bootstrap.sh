#!/usr/bin/env bash
# Issue #4 - section 6: server bootstrap for Amazon Linux 2023.
# Used as EC2 user-data OR run manually over SSH:  sudo bash bootstrap.sh
set -euxo pipefail

dnf update -y
dnf install -y docker git
systemctl enable --now docker
usermod -aG docker ec2-user

# Docker Compose v2 plugin (not shipped in the AL2023 repos)
COMPOSE_VERSION="${COMPOSE_VERSION:-v2.29.7}"
mkdir -p /usr/local/lib/docker/cli-plugins
curl -fsSL "https://github.com/docker/compose/releases/download/${COMPOSE_VERSION}/docker-compose-linux-x86_64" \
  -o /usr/local/lib/docker/cli-plugins/docker-compose
chmod +x /usr/local/lib/docker/cli-plugins/docker-compose

docker --version
docker compose version
git --version
docker run --rm hello-world
