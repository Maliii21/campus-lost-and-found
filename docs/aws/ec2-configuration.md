# EC2 Configuration

Related issues: #4, #10 | Requirement: R1
Owner: Catherine Adel
Final infrastructure reproduction: Omar Ali
Final validation: Maryam Elhabal

## 1. Selected configuration

| Item | Value |
|---|---|
| Region | us-east-1 |
| Availability Zone | us-east-1a |
| AMI | Amazon Linux 2023 |
| AMI ID | ami-00f520ee0512d18fc |
| AMI name | al2023-ami-2023.12.20261217.0-kernel-6.18-x86_64 |
| Instance type | t3.small (2 vCPU, 2 GiB RAM) |
| Root volume | 8 GiB gp3 |
| EBS data volume | 10 GiB encrypted gp3 |
| Data mount | /mnt/ebs-data |
| Public subnet | subnet-0d0f4225556083310 (10.0.1.0/24) |
| Private IPv4 | 10.0.1.45 |
| Public IPv4 | Auto-assigned; may change after stop/start |
| Elastic IP | None |
| IAM instance profile | LabInstanceProfile (LabRole) |
| Metadata service | IMDSv2 required |
| Key pair | campus-lost-and-found-key |
| Instance ID | i-072e45bbff88917e8 |
| Launch method | scripts/aws/02-launch-ec2.sh |

The private SSH key is stored outside the repository.

## 2. Selection rationale

- Amazon Linux 2023: AWS-maintained Linux distribution with Docker support and no additional OS licensing cost.
- t3.small: provides additional memory headroom for Flask and PostgreSQL compared with t3.micro. The selection has not been validated through comparative load testing.
- IMDSv2: reduces exposure to metadata credential theft.
- No Elastic IP: avoids maintaining an unnecessary static address.
- Separate encrypted EBS data volume: preserves PostgreSQL data independently of container recreation.

See docs/cost/preliminary-cost-estimate.md for the estimated operating cost.

## 3. Final verification (Issue #10)

Validation date: 2026-12-18.

| Check | Actual result | Status |
|---|---|---|
| Instance state | Running | PASS |
| Instance placement | Public subnet, us-east-1a | PASS |
| Instance type | t3.small | PASS |
| Instance profile | LabInstanceProfile attached | PASS |
| Docker | 25.0.14 | PASS |
| Docker Compose | v2.29.7 | PASS |
| Git | 2.50.1 | PASS |
| Authorized SSH | Successful login | PASS |
| Application reachability | HTTP 200 | PASS |
| PostgreSQL | Healthy and accepting connections | PASS |
| EBS mount | ext4, read/write | PASS |

## 4. Stop/start recovery

A complete EC2 stop/start test was performed on 2026-12-18 with both application and database containers deployed.

The instance ID and private IPv4 address remained unchanged. The public IPv4 address changed.

After startup:

- Docker started automatically.
- The EBS data volume mounted automatically.
- Both containers returned to a healthy state.
- The application returned HTTP 200 in 0.580634 seconds.
- Both existing database records were preserved.
- The existing S3 image key was preserved in PostgreSQL.

No manual container startup was required.

Image rendering after this restart was not separately tested.

## 5. AWS Academy restrictions

- Learner Lab session and credit limits apply.
- The pre-provisioned LabInstanceProfile is used instead of a custom IAM role.
- No permanent AWS access keys are stored in the application.
- Unused instances should be stopped to conserve credits.

## 6. Evidence and implementation history

Catherine Adel completed the original infrastructure configuration and reusable AWS scripts.

The final shared infrastructure was reproduced by Omar Ali and validated by Maryam Elhabal on 2026-12-18.

Original milestone evidence is retained as historical evidence and does not represent the final resource IDs.

Final evidence:

- evidence/milestone-c/final-infrastructure/
- evidence/milestone-c/networking/13-authorized-ssh-access.png
- evidence/milestone-c/networking/14-final-deployment-verification.png
- evidence/milestone-c/networking/15a-final-infrastructure-verification.png
- evidence/milestone-c/networking/15b-final-infrastructure-verification.png
- evidence/milestone-c/networking/16-before-ec2-restart.png
- evidence/milestone-c/networking/17-ec2-stopped.png
- evidence/milestone-c/networking/18-ec2-started.png
- evidence/milestone-c/networking/19-application-reachability-after-restart.png
- evidence/milestone-c/networking/20-automatic-recovery-verification.png
