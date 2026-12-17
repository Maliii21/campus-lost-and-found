# Campus Lost-and-Found

### A Cloud-Based Lost and Found Management System

CSE363 — Cloud Computing Course Project

## Project Overview

Campus Lost-and-Found is a cloud-based application designed
to help university students, faculty, and staff report,
search for, and recover lost or found personal belongings.

The system provides a centralized platform for managing
lost-and-found reports, storing item information, and
securely managing uploaded images using AWS cloud services.

## Project Objectives

- Provide a centralized lost-and-found reporting platform.
- Support lost and found item submission.
- Enable item searching and filtering.
- Implement a multi-container cloud application.
- Ensure persistent database storage.
- Provide secure object storage and controlled access.
- Demonstrate cloud security, automation, monitoring,
  backup, and recovery.
- Evaluate engineering decisions and cloud resource costs.

## Target Users

- University students
- Faculty members
- University staff

## Core User Workflows

### 1. Report a Lost or Found Item

Users can submit a report containing:

- Item name
- Description
- Category
- Location
- Report type (Lost or Found)
- Optional item image

Report metadata is stored in PostgreSQL.

The current implementation supports temporary local image
storage. Amazon S3 integration remains pending.

### 2. Search and Retrieve Items

Users can search and filter existing reports by:

- Item name
- Report type
- Location
- Category

Item name and location searches support case-insensitive
partial matching. Multiple active filters can be combined.

The application retrieves report metadata from PostgreSQL
using parameterized queries.

The search interface currently displays image placeholders.
Authorized image retrieval through Amazon S3 remains pending.

Both core workflows have been implemented and verified
in the local development environment.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, Bootstrap |
| Backend | Python, Flask |
| Database | PostgreSQL |
| Containerization | Docker, Docker Compose |
| Cloud Computing | Amazon Web Services (AWS) |
| Compute | Amazon EC2 |
| Networking | Amazon VPC |
| Identity and Access | AWS IAM |
| Block Storage | Amazon EBS |
| Object Storage | Amazon S3 |
| Automation | AWS CLI, Shell Scripts |
| Version Control | Git, GitHub |
| Architecture Design | Draw.io |

## Proposed System Architecture

The proposed architecture consists of a Linux EC2 instance
deployed within a custom Amazon VPC.

The application and database will run as separate
Docker containers managed using Docker Compose.

- Public subnet for the EC2 instance.
- Private subnet reserved for future expansion.
- Internet Gateway for public application connectivity.
- Security groups for network access control.
- Flask application container.
- PostgreSQL database container on an internal network.
- Amazon EBS for persistent database storage.
- Private Amazon S3 bucket for uploaded images.
- AWS IAM instance profile for authorized AWS access.

The architecture is subject to implementation results
and AWS Academy Learner Lab restrictions.

Architecture diagrams will be maintained in:

[Architecture Documentation](docs/architecture/)

## Repository Structure

The current implementation includes the following main files
and directories:

```text
campus-lost-and-found/
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── routes.py
│   ├── storage.py
│   ├── templates/
│   └── static/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── database/
│   └── init.sql
├── scripts/
│   └── aws/
├── tests/
│   ├── application-testing-results.md
│   ├── network-security-results.md
│   ├── test-plan.md
│   └── milestone-b-results.md
├── docs/
│   ├── proposal/
│   ├── architecture/
│   ├── research/
│   ├── aws/
│   ├── operations/
│   ├── cost/
│   ├── report/
│   ├── demo/
│   └── contribution-log.md
├── evidence/
│   ├── milestone-a/
│   ├── milestone-b/
│   └── milestone-c/
├── .github/
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

Docker Compose builds the Flask application image and runs it
alongside PostgreSQL. Database and uploaded-image data are stored
in Docker-managed persistent volumes.

Local environment files, virtual environments, database data,
and uploaded test images are not part of the tracked
repository structure.

## Technical Requirements

| ID | Requirement |
|---|---|
| R1 | Amazon EC2 |
| R2 | Amazon VPC and Networking |
| R3 | AWS IAM and Access Control |
| R4 | Amazon EBS and Persistent Storage |
| R5 | Amazon S3 and Protected Object Access |
| R6 | Docker and Multi-container Application |
| R7 | AWS CLI and Automation |
| R8 | Operations, Reliability and Cost Awareness |

## Project Milestones

| Milestone | Description | Target |
|---|---|---|
| A | Proposal and Architecture Approval | Week 11 |
| B | Technical Checkpoint | Week 13 |
| C | Final Submission | Week 14 |

Project tasks and progress are managed using GitHub Issues,
Milestones, Labels, and GitHub Projects.

## Team Members

| Name | Role |
|---|---|
| Maryam Elhabal | Solution Architect / Researcher |
| Catherine Adel | AWS Compute & Networking |
| Omar Ali | Identity & Storage |
| Mohamed Ibrahim | Docker & Deployment |
| Andrew Gamal | Automation & Cost |
| Mahmoud Ahmed | Testing & Documentation |

## Getting Started

### Prerequisites

For the current local development environment:

- Git
- Python 3.13.1 (tested version)
- Docker Engine or Docker Desktop
- PowerShell

For the planned cloud deployment:

- Docker Compose
- AWS CLI
- Authorized AWS Academy Learner Lab access

### Local Development

The current local setup runs Flask in a Python virtual
environment and PostgreSQL in an isolated Docker container.

These instructions are intended for Windows PowerShell
and should be executed from the repository root.

#### 1. Clone the repository

```powershell
git clone https://github.com/Maliii21/campus-lost-and-found.git
cd campus-lost-and-found
```

Use the branch containing the required implementation.

#### 2. Prepare the Python environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Flask==3.1.3 psycopg2-binary==2.9.13
```

These are the dependency versions used during local testing.

#### 3. Configure environment variables

```powershell
$env:POSTGRES_DB = "lostfound"
$env:POSTGRES_USER = "app_user"
$env:POSTGRES_PASSWORD = [guid]::NewGuid().ToString("N")
$env:DB_HOST = "127.0.0.1"
$env:DB_PORT = "5433"
$env:SECRET_KEY = [guid]::NewGuid().ToString("N")
$env:MAX_UPLOAD_SIZE_MB = "5"
$env:ALLOWED_IMAGE_EXTENSIONS = "jpg,jpeg,png,webp"
$env:LOCAL_UPLOAD_PATH = Join-Path (Get-Location).Path "local-data\uploads"
```

The `.env.example` file documents the project configuration
variables.

The current standalone Flask setup reads environment variables
from the running process. Creating a `.env` file alone is not
sufficient to configure this setup.

Never commit actual credentials or secret values.

#### 4. Start PostgreSQL

For a fresh local test environment:

```powershell
$initSql = (Resolve-Path database/init.sql).Path

docker run -d `
  --name lostfound-test-db `
  -e POSTGRES_DB `
  -e POSTGRES_USER `
  -e POSTGRES_PASSWORD `
  -p 127.0.0.1:5433:5432 `
  --mount "type=bind,source=$initSql,target=/docker-entrypoint-initdb.d/init.sql,readonly" `
  postgres:16
```

Verify database readiness:

```powershell
docker exec lostfound-test-db pg_isready -U app_user -d lostfound
```

If the test container already exists, reuse it instead
of creating another container with the same name.

```powershell
docker start lostfound-test-db
$env:POSTGRES_PASSWORD = docker exec lostfound-test-db printenv POSTGRES_PASSWORD
```

The database is initialized using `database/init.sql`.

The temporary host port is bound to localhost for local
development only. The final Compose deployment must keep
PostgreSQL on the internal container network without
publishing its port to the host.

#### 5. Start the Flask application

```powershell
python -m flask --app app:create_app run --host 127.0.0.1 --port 5000
```

Open the following application pages:

- Home: http://127.0.0.1:5000/
- Report an item: http://127.0.0.1:5000/report
- Search items: http://127.0.0.1:5000/search

Use synthetic data when submitting and searching for reports.

The Flask development server is intended for local testing
and is not the final cloud deployment configuration.

#### 6. Stop the local environment

Stop Flask using Ctrl+C.

Stop the PostgreSQL test container:

```powershell
docker stop lostfound-test-db
```

Do not remove the database container or its stored data
unless an intentional and authorized cleanup is required.

### Docker Compose Deployment

Docker Compose runs the Flask application and PostgreSQL as
separate services. The PostgreSQL port is not published to the
host, and its data and uploaded images are stored in persistent
Docker volumes.

These commands are intended for Windows PowerShell from the
repository root.

#### 1. Configure secrets

```powershell
Copy-Item .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Set `SECRET_KEY` and `POSTGRES_PASSWORD` in `.env` to
independently generated values. Keep `.env` private; it is
excluded from version control.

#### 2. Validate and start the services

```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Compose waits for PostgreSQL's health check before starting the
application. The Flask service has its own HTTP health check.
Open `http://localhost:5000/` (or the port configured by
`APP_PORT`) to use the application.

#### 3. Inspect and stop

```powershell
docker compose logs --tail=100 app db
docker compose down
```

`docker compose down` stops and removes the containers but keeps
database records and uploaded files in named volumes. Do not use
`docker compose down --volumes` unless you intentionally want to
delete that persistent data.

The database volume survives container recreation. The current
configuration uses Docker-managed volumes; configuring the
database volume on an Amazon EBS mount remains part of AWS
deployment and verification.

The Docker image has been built and the local Compose services have
been started and verified healthy. The optimized image's home and
database-backed search routes returned HTTP 200. A synthetic report
was submitted and remained searchable after PostgreSQL container
recreation in an isolated test stack. The app service was also stopped
and restarted; it returned healthy and its home and search routes
returned HTTP 200. EBS-backed persistence and AWS deployment remain to
be verified.

See [Docker Compose Troubleshooting](docs/operations/docker-troubleshooting.md)
and [Docker Image Optimization](docs/research/docker-optimization.md)
for local run instructions and measured image-size results. See
[Local Docker Compose Setup](docs/operations/local-setup.md) for a
reproducible local setup.

### AWS Deployment

Initial EC2 and VPC infrastructure configuration and
verification have been completed and documented.

Available documentation:

- [AWS Configuration](docs/aws/)
- [AWS Automation Scripts](scripts/aws/)
- [EC2 Restart Procedure](docs/operations/ec2-restart.md)
- [Networking Evidence](evidence/milestone-b/networking/)

Complete application deployment, EBS integration, protected
S3 access, and final cloud verification remain pending.

## Testing and Verification

The project includes the following mandatory verification tests:

- T1 — Application reachability
- T2 — Container cooperation
- T3 — Data persistence
- T4 — Storage protection
- T5 — Backup and recovery
- T6 — Security
- T7 — Automation
- T8 — Operational failure and recovery

The mandatory test plan has been prepared and mapped to
technical requirements R1–R8.

### Current Testing Results

- 67 documented local application verification checks passed.
- 26 search testing scenarios were documented through
  32 verification checks.
- Both core application workflows were verified locally.
- Temporary local image storage was verified.
- Initial AWS infrastructure configuration was verified.
- Local Docker Compose startup, optimized-image smoke tests, local-volume persistence after container recreation, and app stop/start recovery passed.
- EBS-backed persistence and AWS deployment verification remain pending.

The local verification results do not constitute successful
completion of all mandatory T1–T8 tests.

### Testing Documentation

- [Mandatory Test Plan](tests/test-plan.md)
- [Application Local Testing Results](tests/application-testing-results.md)
- [Milestone B Testing Results](tests/milestone-b-results.md)
- [Network Security Test Results](tests/network-security-results.md)

### Supporting Evidence

- [Application Testing](evidence/milestone-b/application-testing/)
- [Search Testing](evidence/milestone-b/search-testing/)
- [Networking Evidence](evidence/milestone-b/networking/)
- [Milestone C Networking Evidence](evidence/milestone-c/networking/)
- [Docker Service Recovery Evidence](evidence/milestone-c/docker-recovery/service-restart-recovery-2026-12-17.log)

### Individual Contributions

Individual technical contributions, related issues,
commits, and supporting evidence are recorded in:

- [Contribution Log](docs/contribution-log.md)

## Engineering Research

Engineering decisions, alternative solutions, technical
trade-offs, and experimental measurements will be
documented in:

[Research Documentation](docs/research/)

The local image-size comparison and non-root verification are recorded in
[Docker Image Optimization](docs/research/docker-optimization.md).

## Cost Management

AWS resource costs, pricing assumptions, budget tracking,
and resource cleanup procedures will be documented in:

[Cost Documentation](docs/cost/)

## Security Guidelines

- Never commit AWS credentials or private keys.
- Never commit real environment secrets.
- Use synthetic data for development and testing.
- Keep the PostgreSQL database inaccessible from the
  public internet.
- Keep application S3 storage private.
- Use authorized AWS identity and access mechanisms.
- Remove sensitive information from screenshots and logs.
- Do not provision unauthorized chargeable AWS resources.

## Contribution Guidelines

All team members should:

1. Work on their assigned GitHub Issues.
2. Create a dedicated branch for each task.
3. Write clear and meaningful commit messages.
4. Submit pull requests for review.
5. Link pull requests to the relevant issues.
6. Update task status and implementation checklists.
7. Document technical contributions and test evidence.
8. Follow the project security guidelines.

## Project Status

Current milestone: Milestone B — Technical Checkpoint.

### Completed and Verified

- Initial application architecture and database design.
- Local Flask reporting workflow.
- PostgreSQL schema and local database integration.
- Temporary local image storage.
- Search and retrieval workflow.
- Local application testing and evidence collection.
- Initial EC2 and VPC infrastructure configuration.
- Infrastructure configuration verification.
- Mandatory T1–T8 test plan.
- Initial Milestone B testing results.

### Pending Integration and Verification

- Dockerfile and Docker Compose configuration.
- Local multi-container application testing.
- Internal container networking verification.
- Database persistence after container recreation.
- Amazon EBS integration and recovery testing.
- Amazon S3 integration and authorized image retrieval.
- Complete AWS application deployment.
- Network connectivity and IAM operation testing.
- Complete CLI and automation verification.
- Final mandatory T1–T8 test execution.
- Engineering experiments and final cost evaluation.

The current local development environment is not the final
cloud deployment.

Milestone B remains incomplete until the remaining technical
checkpoint requirements have been demonstrated and documented.

All cloud activities remain subject to AWS Academy Learner Lab
restrictions and project requirements.

## Academic Notice

This project is developed for educational purposes as part
of the CSE363 Cloud Computing course.
