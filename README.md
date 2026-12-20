# Campus Lost-and-Found

### A Cloud-Based Lost and Found Management System

CSE363 — Cloud Computing Course Project

**Milestone C — Final Submission Preparation**

**Optional bonus** — See [Campus AI Assistant and MCP](docs/bonus-ai-mcp.md) for the MCP server, AI agent, authentication, Claude/Codex setup, and AWS HTTPS deployment.

## Bonus Quick Start

Configure secure values in `.env`, then start the local or AWS bonus stack:

```powershell
docker compose -f compose.yaml -f compose.bonus.yaml up --build -d
```

For AWS with EBS persistence:

```bash
docker compose -p campus-lost-and-found \
  -f compose.yaml -f compose.aws.yaml -f compose.bonus.yaml \
  up --build -d
```

The MCP endpoint is `/mcp`. Every MCP request requires `Authorization: Bearer <token>`. Use `MCP_READ_TOKEN` for Claude/Codex demonstrations and `MCP_WRITE_TOKEN` only for explicit report creation.

Codex configuration:

```text
export MY_PROJECT_MCP_TOKEN="<read-or-write-token>"
```

```toml
[mcp_servers.campus_lost_found]
url = "https://mcp.example.edu/mcp"
bearer_token_env_var = "MY_PROJECT_MCP_TOKEN"
```

## 1. Project Overview

Campus Lost-and-Found is a cloud-based application designed to help university students, faculty, and staff report, search for, and recover lost or found personal belongings.

The system provides a centralized platform for managing lost-and-found reports, storing item information, and securely retrieving uploaded item images.

The application is deployed on Amazon Web Services using a multi-container architecture with Docker Compose, persistent PostgreSQL storage on Amazon EBS, and protected image storage on Amazon S3.

The final AWS deployment and all eight mandatory project tests have been successfully verified.

## Application Demo

A short demonstration of the Campus Lost and Found application deployed on AWS, showcasing item reporting, image uploads, search, filtering, and report retrieval.

https://github.com/user-attachments/assets/c5740dd4-ff96-4015-b60f-6591287fb6d2

---

## 2. Project Objectives

- Provide a centralized lost-and-found reporting platform.
- Support lost and found item submission.
- Enable item searching and filtering.
- Implement a multi-container cloud application.
- Ensure persistent database storage.
- Provide protected object storage and controlled image access.
- Demonstrate cloud security, automation, monitoring, backup, and recovery.
- Evaluate engineering decisions and cloud resource costs.

## 3. Target Users

- University students
- Faculty members
- University staff

## 4. Core User Workflows

### Report a Lost or Found Item

Users can submit a report containing:

- Item name
- Description
- Category
- Location
- Report type (Lost or Found)
- Optional item image

Report metadata is stored in PostgreSQL.

In the AWS deployment, uploaded images are stored in a private Amazon S3 bucket, while their object keys are stored in PostgreSQL.

The local development environment supports local image storage.

### Search and Retrieve Items

Users can search and filter existing reports by:

- Item name
- Report type
- Location
- Category

Item name and location searches support case-insensitive partial matching. Multiple active filters can be combined.

The application retrieves report metadata using parameterized PostgreSQL queries.

Images stored in Amazon S3 are retrieved using short-lived presigned URLs. Reports without images display a placeholder.

Both core workflows were verified locally and on the final AWS deployment.

## 5. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, Bootstrap |
| Backend | Python, Flask |
| Application server | Gunicorn |
| Database | PostgreSQL 16 |
| Containerization | Docker, Docker Compose |
| Cloud provider | Amazon Web Services |
| Compute | Amazon EC2 |
| Networking | Amazon VPC |
| Identity and access | AWS IAM |
| Persistent block storage | Amazon EBS |
| Object storage | Amazon S3 |
| Monitoring | Amazon CloudWatch, Linux and Docker tools |
| Automation | AWS CLI, Bash scripts |
| Version control | Git, GitHub |
| Architecture design | Draw.io |

## 6. Final System Architecture

![Final System Architecture](docs/architecture/final-architecture.png)

The final architecture uses a single Amazon EC2 instance deployed within a custom Amazon VPC.

The application and database run as separate Docker containers managed using Docker Compose.

### AWS Infrastructure

| Component | Final Configuration |
|---|---|
| Region | us-east-1 |
| Availability Zone | us-east-1a |
| EC2 instance type | t3.small |
| Operating system | Amazon Linux 2023 |
| VPC CIDR | 10.0.0.0/16 |
| Public subnet | 10.0.1.0/24 |
| Private subnet | 10.0.2.0/24 |
| Application port | TCP 5000 |
| Administrative access | Restricted SSH on TCP 22 |
| Database port | TCP 5432, not published externally |
| Persistent storage | Encrypted 10 GiB gp3 EBS volume |
| Object storage | Private S3 bucket with versioning and SSE-S3 encryption |
| IAM access | Learner Lab instance profile and temporary credentials |

The private subnet is reserved for future expansion and does not contain deployed application resources.

### Application and Data Flow

1. An authorized user accesses the Flask application through the EC2 public endpoint.
2. The Flask container communicates with PostgreSQL through the Docker Compose network.
3. PostgreSQL stores persistent data on the mounted EBS volume.
4. Flask uploads item images to the private S3 bucket using temporary instance profile credentials.
5. Image object keys are stored in PostgreSQL.
6. Short-lived presigned URLs provide controlled image retrieval.

PostgreSQL is not directly accessible from the public internet.

Architecture documentation:

- [Final Architecture Diagram — Editable](docs/architecture/final-architecture.drawio)
- [Architecture Rationale](docs/architecture/architecture-rationale.md)
- [Application Design](docs/architecture/application-design.md)
- [Database ERD](docs/architecture/database-erd.png)

## 7. Repository Structure

```text
campus-lost-and-found/
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── routes.py
│   ├── storage.py
│   ├── templates/
│   └── static/
├── database/
│   └── init.sql
├── scripts/
│   ├── aws/
│   └── inspect-infrastructure.sh
├── tests/
│   ├── application-testing-results.md
│   ├── network-security-results.md
│   ├── persistence-recovery-results.md
│   ├── storage-security-results.md
│   ├── milestone-b-results.md
│   ├── test-plan.md
│   ├── final-test-results.md
│   └── defect-log.md
├── docs/
│   ├── proposal/
│   ├── architecture/
│   ├── research/
│   ├── aws/
│   ├── operations/
│   ├── cost/
│   ├── report/
│   ├── demo/
│   ├── requirements-traceability.md
│   ├── milestone-b-checkpoint.md
│   └── contribution-log.md
├── evidence/
│   ├── milestone-a/
│   ├── milestone-b/
│   └── milestone-c/
├── .github/
├── Dockerfile
├── compose.yaml
├── compose.aws.yaml
├── requirements.txt
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

Local environment files, credentials, virtual environments, runtime database data, and local uploaded images are excluded from version control.

## 8. Getting Started

### Prerequisites

For local deployment:

- Git
- Docker Engine or Docker Desktop with Linux container support
- Docker Compose
- PowerShell for the following Windows instructions

For AWS deployment:

- Authorized AWS Academy Learner Lab access
- AWS CLI with temporary authorized credentials
- Amazon EC2 running Amazon Linux 2023
- Docker and Docker Compose
- Configured VPC and security group
- Configured EBS storage and S3 bucket
- Authorized EC2 instance profile

### Local Docker Compose Deployment

Execute the following commands from Windows PowerShell.

#### Step 1 — Clone the repository

```powershell
git clone https://github.com/Maliii21/campus-lost-and-found.git
cd campus-lost-and-found
```

Use the branch containing the required implementation.

#### Step 2 — Verify Docker availability

```powershell
docker --version
docker compose version
```

Docker must be running before starting the application.

#### Step 3 — Configure environment variables

Create the local environment file if it does not already exist:

```powershell
if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
}
```

Open `.env` and configure unique values for:

- `SECRET_KEY`
- `POSTGRES_PASSWORD`

Keep the default local database configuration unless a different configuration is required.

Leave `S3_BUCKET` empty for local image storage.

Do not overwrite an existing environment file or change the database password without considering the existing PostgreSQL volume configuration.

Never commit `.env` or actual credentials.

#### Step 4 — Build and start the application

```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Wait until both application and database containers report a healthy status.

#### Step 5 — Access the application

- Home: http://127.0.0.1:5000/
- Report an item: http://127.0.0.1:5000/report
- Search items: http://127.0.0.1:5000/search

Use synthetic data when submitting and searching for reports.

The application is published on host port 5000.

PostgreSQL communicates with Flask through the Docker Compose network and is not published to a host port.

#### Step 6 — Verify service readiness and logs

Using the default database user and database name:

```powershell
docker compose exec -T db pg_isready -U app_user -d lostfound
docker compose logs --tail 50 app db
```

The application runs using Gunicorn under a non-root container user.

#### Step 7 — Stop or restart the environment

Stop the services:

```powershell
docker compose stop
```

Restart the existing services:

```powershell
docker compose start
```

Remove the containers and network while retaining named volumes:

```powershell
docker compose down
```

Local database records are stored in the PostgreSQL named volume.

Do not use `docker compose down --volumes` unless permanent removal of local stored data is explicitly intended and authorized.

Additional local documentation:

- [Local Setup Guide](docs/operations/local-setup.md)
- [Docker Troubleshooting](docs/operations/docker-troubleshooting.md)
- [Milestone B Testing Results](tests/milestone-b-results.md)

## 9. AWS Deployment

The final AWS deployment was successfully implemented and verified during Milestone C.

### Deployment Procedure

1. Configure the custom VPC, subnets, route tables, Internet Gateway, and security group.
2. Launch the authorized EC2 instance.
3. Install Git, Docker, and Docker Compose.
4. Attach and configure the encrypted EBS data volume.
5. Configure persistent mounting and Docker mount protection.
6. Configure the private S3 bucket, versioning, encryption, and instance profile access.
7. Transfer or clone the application source code to EC2.
8. Configure the protected `.env` file using the required AWS and application settings.
9. Validate the Docker Compose configuration.
10. Build and start the application and database containers.
11. Verify service health, application connectivity, database persistence, and image retrieval.

The complete infrastructure and deployment instructions are available in the [AWS Deployment Guide](docs/operations/aws-deployment.md).

### AWS Runtime Commands

After completing the required infrastructure, storage, and environment configuration, execute the following commands from the deployment directory on EC2.

Verify the EBS mount:

```bash
findmnt /mnt/ebs-data
```

Do not start the AWS deployment unless the expected EBS volume is correctly mounted.

Define the Compose command:

```bash
dc() {
    docker compose -p campus-lost-and-found \
        -f compose.yaml -f compose.aws.yaml "$@"
}
```

Validate and start the deployment:

```bash
dc config --quiet
dc up --build -d
dc ps
```

Verify database readiness and application connectivity:

```bash
dc exec -T db pg_isready -U app_user -d lostfound
curl -I http://127.0.0.1:5000/
dc logs --tail 50 app db
```

The application is accessible from an authorized client using the current EC2 public IPv4 address and TCP port 5000.

The public IPv4 address may change after EC2 stop/start. Always verify the current endpoint before connecting.

### AWS Configuration Documentation

| Component | Documentation |
|---|---|
| EC2 | [EC2 Configuration](docs/aws/ec2-configuration.md) |
| VPC | [VPC Configuration](docs/aws/vpc-configuration.md) |
| Security groups | [Security Groups](docs/aws/security-groups.md) |
| Server preparation | [Server Bootstrap](docs/aws/server-bootstrap.md) |
| IAM | [IAM Configuration](docs/aws/iam-configuration.md) |
| IAM permissions | [IAM Permission Matrix](docs/aws/iam-permission-matrix.md) |
| EBS | [EBS Configuration](docs/aws/ebs-configuration.md) |
| S3 | [S3 Configuration](docs/aws/s3-configuration.md) |
| Infrastructure scripts | [AWS Automation Scripts](scripts/aws/) |

## 10. Technical Requirements

| ID | Requirement | Implementation Status |
|---|---|---|
| R1 | Amazon EC2 | Implemented and verified |
| R2 | Amazon VPC and Networking | Implemented and verified |
| R3 | AWS IAM and Access Control | Implemented with documented Learner Lab restrictions |
| R4 | Amazon EBS and Persistent Storage | Implemented and verified |
| R5 | Amazon S3 and Protected Object Access | Implemented and verified |
| R6 | Docker and Multi-container Application | Implemented and verified |
| R7 | AWS CLI and Automation | Implemented and verified |
| R8 | Operations, Reliability and Cost Awareness | Implemented; final teardown deferred |

See the [Requirements Traceability Matrix](docs/requirements-traceability.md) for detailed implementation and verification references.

## 11. Final Testing and Verification

The mandatory project tests were completed during Milestone C on 18–19 December 2026.

| Test ID | Test | Final Result |
|---|---|---|
| T1 | Application reachability | PASS |
| T2 | Container cooperation | PASS |
| T3 | Data persistence | PASS |
| T4 | Storage protection | PASS |
| T5 | Backup and recovery | PASS |
| T6 | Security | PASS |
| T7 | Automation | PASS |
| T8 | Operational failure and recovery | PASS |

### Final Test Statistics

| Metric | Result |
|---|---|
| Mandatory tests | 8 |
| Passed | 8 |
| Failed | 0 |
| Conditional | 0 |
| Mandatory pass rate | 100% |
| Additional APP-06 integration test | PASS |

The initial conditional unauthorized SSH result was resolved through follow-up verification using two different Internet networks on 19 December 2026.

Additional application integration testing verified that an uploaded S3 image version was successfully removed following a simulated database insertion failure.

All four existing report records were preserved during the additional integration test.

### Testing Documentation

- [Final Test Results](tests/final-test-results.md)
- [Mandatory Test Plan](tests/test-plan.md)
- [Defect Log](tests/defect-log.md)
- [Application Testing Results](tests/application-testing-results.md)
- [Network Security Results](tests/network-security-results.md)
- [Persistence and Recovery Results](tests/persistence-recovery-results.md)
- [Storage Security Results](tests/storage-security-results.md)
- [Milestone B Testing Results](tests/milestone-b-results.md)

### Supporting Evidence

- [Milestone A Evidence](evidence/milestone-a/)
- [Milestone B Evidence](evidence/milestone-b/)
- [Milestone C Evidence](evidence/milestone-c/)
- [Final Docker Deployment](evidence/milestone-c/docker-deployment/)
- [Final Application Integration Testing](evidence/milestone-c/final-testing/)
- [Final Unauthorized SSH Verification](evidence/milestone-c/network-security/net-03/)

Historical local testing results are retained separately from final AWS verification results.

## 12. Engineering Research

Engineering decisions were evaluated using technical trade-offs, resource requirements, operational complexity, cost assumptions, and experimental measurements.

| Decision | Selected Approach |
|---|---|
| EC2 instance sizing | t3.small |
| Persistent database storage | Direct EBS-backed bind mount |
| Application container image | Python slim-based image with non-root execution |

The local Docker image comparison measured a reduction from approximately 1,575.8 MiB to 193.4 MiB, representing an approximately 87.7% reduction in image size.

The optimized application image was subsequently deployed successfully on AWS.

Research documentation:

- [Decision 01 — EC2 Instance Selection](docs/research/decision-01.md)
- [Decision 02 — Persistent Storage](docs/research/decision-02.md)
- [Decision 03 — Docker Image Optimization](docs/research/decision-03.md)
- [Experimental Results](docs/research/experiment-results.md)
- [Docker Optimization](docs/research/docker-optimization.md)

The measured image-size reduction does not independently establish equivalent improvements in application performance or deployment time.

## 13. Automation and Operations

The project includes reusable AWS CLI scripts for infrastructure configuration and verification.

The infrastructure inspection script retrieves information across EC2, VPC, EBS, snapshots, and S3 without modifying deployed resources.

Operational verification includes:

- EC2 status checks.
- CloudWatch CPU and network metrics.
- Operating system resource usage.
- Docker container health and resource usage.
- PostgreSQL readiness checks.
- Controlled application failure diagnosis and recovery.
- EBS snapshot creation and restoration.

Operations documentation:

- [AWS CLI Setup](docs/operations/aws-cli-setup.md)
- [AWS CLI Operations](docs/operations/aws-cli-operations.md)
- [Infrastructure Inspection Script](scripts/inspect-infrastructure.sh)
- [Monitoring](docs/operations/monitoring.md)
- [Failure Recovery](docs/operations/failure-recovery.md)
- [Backup and Restore](docs/operations/backup-restore.md)
- [EC2 Restart Procedure](docs/operations/ec2-restart.md)

## 14. Cost Management

The final estimated AWS resource cost is approximately **USD 6.32**, based on the documented usage and pricing assumptions.

The estimate includes EC2 compute, EBS storage, snapshot storage, S3 storage and requests, network transfer, and public IPv4 usage.

This value is an estimate rather than a confirmed AWS invoice.

Cost documentation:

- [Final Cost Analysis](docs/cost/final-cost-analysis.md)
- [Preliminary Cost Estimate](docs/cost/preliminary-cost-estimate.md)
- [Budget Tracking](docs/cost/budget-tracking.md)

## 15. Troubleshooting

| Issue | Recommended Verification |
|---|---|
| Application is unreachable | Check EC2 status, current public IPv4 address, authorized security group source, and application container health. |
| SSH connection fails | Verify the current EC2 endpoint and authorized IPv4 CIDR. |
| Database connection fails | Check PostgreSQL readiness, environment configuration, Compose networking, and container logs. |
| EBS storage is unavailable | Verify the expected EBS mount before starting Docker services. |
| Images are not displayed | Verify S3 configuration, stored object keys, instance profile access, and presigned URL validity. |
| Compose services are not found | Use the documented Compose project name and configuration files. |
| Bash scripts fail on Linux | Check script permissions and Unix LF line endings. |

Additional references:

- [Docker Troubleshooting](docs/operations/docker-troubleshooting.md)
- [Defect Log](tests/defect-log.md)
- [AWS Deployment Guide](docs/operations/aws-deployment.md)

## 16. Resource Cleanup

AWS resources must be managed within the authorized Learner Lab environment.

After completing the required demonstration and submission activities:

1. Preserve required documentation and verification evidence.
2. Confirm that no further live demonstration is required.
3. Stop application services safely.
4. Review the cleanup checklist and identify project-owned resources.
5. Remove unnecessary resources only after authorization.
6. Verify the remaining resources and budget status.

Final destructive teardown has not yet been performed.

Stopping EC2 does not automatically remove EBS volumes, snapshots, or S3 storage. Retained resources may continue to incur charges.

Follow the [Resource Cleanup Checklist](docs/operations/cleanup-checklist.md).

## 17. Security Guidelines

- Never commit AWS credentials, session tokens, or private keys.
- Never commit actual environment secrets.
- Use synthetic data for development and testing.
- Restrict application and administrative access to authorized sources.
- Keep PostgreSQL inaccessible from the public internet.
- Keep application S3 storage private.
- Use temporary authorized AWS credentials.
- Remove sensitive information from screenshots and logs.
- Do not provision unauthorized chargeable AWS resources.

## 18. Known Limitations

- Full IAM policy inspection is restricted by the AWS Academy Learner Lab environment.
- Strict least-privilege compliance was not independently established.
- The architecture uses a single EC2 instance and does not implement multi-instance high availability.
- Image validation is limited to implemented file extension and size restrictions.
- Presigned URL expiration is configured but was not separately tested by waiting for expiration.
- Independent reproduction used separate project workspaces on the same physical workstation.
- Operational failure testing demonstrated controlled application failure and manual recovery rather than an unexpected database crash.
- The EBS missing-mount failure scenario was not deliberately induced.
- Final resource teardown remains deferred until demonstration and submission activities are complete.

These limitations are documented in the [Final Test Results](tests/final-test-results.md) and [Defect Log](tests/defect-log.md).

## 19. Project Milestones

| Milestone | Description | Target |
|---|---|---|
| A | Proposal and Architecture Approval | Week 11 |
| B | Technical Checkpoint | Week 13 |
| C | Final Submission | Week 14 |

Project tasks and progress are managed using GitHub Issues, Milestones, Labels, and GitHub Projects.

Historical project documentation:

- [Project Proposal](docs/proposal/Proposal.pdf)
- [Milestone B Technical Checkpoint](docs/milestone-b-checkpoint.md)

### Final Submission Documentation

- [Final Technical Report](docs/report/Final-Technical-Report.pdf)
- [AI Assistance Declaration](docs/report/ai-assistance-declaration.md)
- [Final Test Results](tests/final-test-results.md)
- [Defect Log](tests/defect-log.md)
- [Contribution Log](docs/contribution-log.md)
- [Milestone C Evidence](evidence/milestone-c/)

## 20. Team Members

| Name | Role |
|---|---|
| Maryam Elhabal | Solution Architect / Researcher |
| Catherine Adel | AWS Compute & Networking |
| Omar Ali | Identity & Storage |
| Mohamed Ibrahim | Docker & Deployment |
| Andrew Gamal | Automation & Cost |
| Mahmoud Ahmed | Testing & Documentation |

Individual and collaborative technical contributions, related issues, commits, and supporting evidence are recorded in the [Contribution Log](docs/contribution-log.md).

## 21. Contribution Guidelines

All team members should:

1. Work on their assigned GitHub Issues.
2. Use dedicated development branches.
3. Write clear and meaningful commit messages.
4. Submit pull requests for review.
5. Link pull requests to relevant issues.
6. Update task status and implementation checklists.
7. Document technical contributions and test evidence.
8. Follow the project security guidelines.

## 22. Project Status

Current milestone: Milestone C — Final Submission.

Last updated: 19 December 2026.

### Completed and Verified

- Core lost-and-found application workflows.
- Local and AWS multi-container deployment.
- Final AWS infrastructure configuration.
- EBS-backed database persistence.
- Snapshot-based database recovery.
- Private S3 image storage and protected retrieval.
- Network access restrictions and selected IAM operations.
- Docker image optimization.
- AWS CLI automation and operational monitoring.
- Controlled service failure and recovery.
- All eight mandatory project tests.
- Additional S3 failure-cleanup integration testing.
- Final test results and defect documentation.
- Engineering decisions and estimated cost analysis.
- Final technical report preparation and PDF export.
- AI assistance declaration preparation.
- Final contribution log update and local reference verification.

### Remaining Finalization Activities

- Final evidence and repository review.
- Team confirmation of individual contributions and AI assistance.
- Demonstration preparation.
- Submission checklist.
- Final pull request and review.
- Demonstration, submission, and authorized resource cleanup.

## 23. Academic Notice

This project is developed for educational purposes as part of the CSE363 Cloud Computing course.

All AWS activities are subject to the authorized AWS Academy Learner Lab environment and applicable course requirements.
