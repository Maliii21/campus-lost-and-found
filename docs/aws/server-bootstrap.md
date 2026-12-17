# Server Bootstrap

Related issues: #4, #10 | Requirement: R1 | Owner: Catherine Adel

## 1. Connect

    ssh -i ~/.ssh/campus-lost-and-found-ed25519 ec2-user@<EC2_PUBLIC_IP>

## 2. Reproducible installation (Amazon Linux 2023)

Automated: `sudo bash scripts/aws/bootstrap.sh`. It performs:

    sudo dnf update -y
    sudo dnf install -y docker git
    sudo systemctl enable --now docker
    sudo usermod -aG docker ec2-user          # re-login for the group to apply
    sudo mkdir -p /usr/local/lib/docker/cli-plugins
    sudo curl -fsSL https://github.com/docker/compose/releases/download/v2.29.7/docker-compose-linux-x86_64 \
         -o /usr/local/lib/docker/cli-plugins/docker-compose
    sudo chmod +x /usr/local/lib/docker/cli-plugins/docker-compose

## 3. Verification

    docker --version
    docker compose version
    git --version
    docker run --rm hello-world

| Component | Version recorded | 
|---|---|
| Docker Engine | 25.0.14 |
| Docker Compose | v2.29.7 |
| Git | 2.50.1 |

## 4. Troubleshooting

| Symptom | Check |
|---|---|
| SSH timeout | Your public IP changed -> update the TCP 22 rule to the new /32. Instance has a new public IP after restart. |
| `permission denied` on docker | Log out/in after `usermod -aG docker`. |
| Compose plugin not found | Confirm the file exists in `/usr/local/lib/docker/cli-plugins/` and is executable. |
| Lab credentials expired | Restart the lab session and refresh AWS CLI credentials. |

## 5. Handover

Server readiness communicated to Mohamed (Docker deployment): 2026-12-13, https://github.com/Maliii21/campus-lost-and-found/issues/4#issuecomment-7662868982

Note: the repository must be cloned on branch `dev/catherine` (or `main` after merge) to get `scripts/aws/bootstrap.sh`; a default clone of `main` does not contain it until the PR is merged.
