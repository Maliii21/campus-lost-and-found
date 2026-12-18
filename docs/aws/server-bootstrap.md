# Server Bootstrap

Related issues: #4, #10 | Requirement: R1
Owner: Catherine Adel
Final infrastructure reproduction: Omar Ali
Final validation: Maryam Elhabal

## 1. Connect

Retrieve the current EC2 public IPv4 address before connecting.

From Windows PowerShell:

    ssh -i "$HOME\.ssh\campus-lost-and-found-key.pem" ec2-user@<EC2_PUBLIC_IP>

Keep the private key outside the repository.

## 2. Reproducible installation

Operating system: Amazon Linux 2023.

Run the existing bootstrap script on the EC2 instance:

    sudo bash scripts/aws/bootstrap.sh

The script performs:

    sudo dnf update -y
    sudo dnf install -y docker git
    sudo systemctl enable --now docker
    sudo usermod -aG docker ec2-user
    sudo mkdir -p /usr/local/lib/docker/cli-plugins
    sudo curl -fsSL https://github.com/docker/compose/releases/download/v2.29.7/docker-compose-linux-x86_64 -o /usr/local/lib/docker/cli-plugins/docker-compose
    sudo chmod +x /usr/local/lib/docker/cli-plugins/docker-compose

Reconnect after adding ec2-user to the Docker group.

## 3. Verification

    docker --version
    docker compose version
    git --version
    docker run --rm hello-world

| Component | Recorded result | Status |
|---|---|---|
| Docker Engine | 25.0.14 | PASS |
| Docker Compose | v2.29.7 | PASS |
| Git | 2.50.1 | PASS |
| Hello-world container | Successful execution | PASS |
| Non-root Docker access | Successful | PASS |

## 4. Final deployment readiness

Verified on 2026-12-18:

- Docker service active.
- EBS mounted at /mnt/ebs-data.
- Flask and PostgreSQL containers healthy.
- PostgreSQL accepting connections.
- Application reachable on TCP 5000.
- PostgreSQL host port bindings empty.
- Docker, EBS and both containers recovered automatically after EC2 stop/start.

The AWS deployment uses both compose.yaml and compose.aws.yaml.

The Docker service has a mount dependency on /mnt/ebs-data to protect the database storage configuration.

## 5. Troubleshooting

| Symptom | Resolution |
|---|---|
| SSH timeout | Check the current EC2 public IP and authorized administrator CIDR. |
| Docker permission denied | Reconnect after adding the user to the Docker group. |
| Compose plugin missing | Check the plugin location and executable permissions. |
| Lab credentials expired | Restart the lab session and refresh credentials. |
| Shell script fails due to CRLF | Convert the transferred shell scripts to LF line endings. |
| EBS mount unavailable | Verify the correct volume and mount before starting the deployment. |

Windows CRLF line endings caused shell script execution errors during final infrastructure reproduction.

The transferred scripts were normalized to LF and successfully executed. The repository-wide line-ending configuration was not changed as part of this validation.

## 6. Handover and evidence

Original server readiness handover by Catherine Adel:

https://github.com/Maliii21/campus-lost-and-found/issues/4#issuecomment-7662868982

Final infrastructure reproduction and bootstrap were completed by Omar Ali.

Final deployment and restart validation were performed by Maryam Elhabal on 2026-12-18.

Evidence:

- evidence/milestone-c/final-infrastructure/05-server-bootstrap-verification.png
- evidence/milestone-c/networking/14-final-deployment-verification.png
- evidence/milestone-c/networking/20-automatic-recovery-verification.png
