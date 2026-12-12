# EC2 Configuration

Related issues: #4, #10 | Requirement: R1 | Owner: Catherine Adel

> Fill every `<...>` from the real console / CLI output. Do not write a value you did not verify.

## 1. Selected configuration

| Item | Value |
|---|---|
| Region | us-east-1 |
| Availability Zone | us-east-1a (to be confirmed with Omar for the EBS data volume) |
| AMI | Amazon Linux 2023 (latest via SSM parameter) - ID: `ami-077b05da33b42e8ba` |
| Instance type | t3.small (2 vCPU, 2 GiB RAM) |
| Root volume | 8 GB gp3 |
| Subnet | public subnet `subnet-01dd75d237752c354` (10.0.1.0/24) |
| Public IPv4 | auto-assigned (no Elastic IP -> changes after stop/start) |
| IAM instance profile | LabInstanceProfile (LabRole) |
| Metadata service | IMDSv2 required |
| Key pair | `campus-lost-and-found-key` (private key kept outside the repository) |
| Instance ID | `i-0783d990204780091` |
| Launch method | `scripts/aws/02-launch-ec2.sh` (AWS CLI, CloudShell) |

## 2. Selection rationale

- **Linux AMI:** Amazon Linux 2023 - AWS-maintained, supports Docker from its repositories, no extra OS licensing cost.
- **t3.small:** two containers (Flask + PostgreSQL) need more headroom than the 1 GiB of t3.micro; price (~$0.0208/h, see `docs/cost/preliminary-cost-estimate.md`) fits the $5-$7 budget. Not yet validated by load testing - record any measurement in `docs/research/`.
- **IMDSv2 only:** prevents SSRF-style credential theft from the metadata endpoint.
- **No Elastic IP:** saves cost; trade-off is a new IP after each stop/start (see `docs/operations/ec2-restart.md`).

## 3. Verification (Issue #10)

| Check | Expected | Actual | Status |
|---|---|---|---|
| Instance state | running | running at launch (script waited for `instance-running`) | PASS |
| Status checks | 2/2 passed | script waited for `instance-status-ok` before printing the IP; console screenshot: `<add file name>` | PASS |
| Docker / Compose installed | versions printed | Docker 25.0.14, Compose v2.29.7, Git 2.50.1 (see server-bootstrap.md) | PASS |
| Instance profile attached | LabInstanceProfile | launch accepted with `LabInstanceProfile`; console check: `<add screenshot>` | `<confirm>` |

## 4. AWS Academy restrictions encountered

- Lab session lasts 4 hours; instances must be stopped/restarted per session.
- Budget: $50 credits (Learner Lab).
- IAM roles cannot be created; the pre-provisioned `LabInstanceProfile` is used.
- `<add any other restriction you actually hit>`
