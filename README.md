# Campus Lost-and-Found

### A Cloud-Based Lost and Found Management System

CSE363 — Cloud Computing Course Project

## Project Overview

Campus Lost-and-Found is a cloud-based application designed
to help university students, faculty, and staff report,
search for, and recover lost or found personal belongings.

The system provides a centralized platform for managing
lost-and-found reports and storing item information.

The current implementation operates locally using Docker
Compose. Integration with AWS services for cloud deployment,
persistent storage, and protected image access remains
in progress.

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
in the standalone local development environment and
independently reproduced using Docker Compose on
17 December 2026.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, Bootstrap |
| Backend | Python, Flask |
| Application Server | Gunicorn |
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

The application and database currently run as separate
Docker containers managed using Docker Compose in the
verified local environment.

The same multi-container architecture is intended for
the AWS deployment.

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
│   ├── milestone-b-checkpoint.md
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

The Dockerfile, compose.yaml, and requirements.txt files
have been implemented and verified through independent
local Docker Compose testing.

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

For local Docker Compose deployment:

- Git
- Docker Engine or Docker Desktop with Linux container support
- Docker Compose
- PowerShell for the following Windows instructions

For the planned AWS deployment:

- Authorized AWS Academy Learner Lab access
- AWS CLI
- Docker and Docker Compose on the EC2 instance

### Local Docker Compose Deployment

The verified local environment runs Flask and PostgreSQL
as separate Docker containers connected through an internal
Docker network.

The following instructions are intended for Windows
PowerShell and should be executed from the repository root.

#### 1. Clone the repository

```powershell
git clone https://github.com/Maliii21/campus-lost-and-found.git
cd campus-lost-and-found
```

Use the branch containing the required implementation.

#### 2. Verify Docker availability

```powershell
docker --version
docker compose version
```

Docker must be running before starting the application.

#### 3. Configure the environment

Create the local environment file if it does not already exist:

```powershell
if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
}
```

Open `.env` and configure unique values for:

- `SECRET_KEY`
- `POSTGRES_PASSWORD`

Keep the remaining default settings unless a different
local configuration is required.

Do not overwrite an existing `.env` file or change the
database password without considering the existing
PostgreSQL volume configuration.

The `.env` file is excluded from Git. Never commit
actual credentials or secret values.

#### 4. Validate and start the application

```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Wait until both application and database services
report a healthy status.

#### 5. Access the application

- Home: http://127.0.0.1:5000/
- Report an item: http://127.0.0.1:5000/report
- Search items: http://127.0.0.1:5000/search

Use synthetic data when submitting and searching for reports.

The application is published on host port 5000 by default.
PostgreSQL communicates with the application through
the internal Docker network and is not published to
a host port.

#### 6. Verify service readiness and logs

Using the default database name and user:

```powershell
docker compose exec -T db pg_isready -U app_user -d lostfound
docker compose logs --tail 50 app db
```

The application runs using Gunicorn under a non-root
container user.

#### 7. Stop or restart the environment

Stop the running services:

```powershell
docker compose stop
```

Start the existing services again:

```powershell
docker compose start
```

To remove the containers and network while retaining
the named volumes:

```powershell
docker compose down
```

Database records are stored in the PostgreSQL named volume.

Do not use `docker compose down --volumes` unless permanent
removal of the stored local data is explicitly intended
and authorized.

### Local Setup Documentation

Detailed configuration, verification, persistence testing,
and troubleshooting instructions are available in:

- [Local Setup Guide](docs/operations/local-setup.md)
- [Docker Troubleshooting](docs/operations/docker-troubleshooting.md)
- [Milestone B Testing Results](tests/milestone-b-results.md)

The local Docker Compose setup was initially implemented
and verified by Mohamed Ibrahim and independently reproduced
by Maryam Elhabal on 17 December 2026.

Local named-volume persistence does not establish
Amazon EBS-backed persistence.

The original standalone application testing results
remain documented separately in
[Application Local Testing Results](tests/application-testing-results.md).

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

- 67 documented standalone local application verification
  checks passed.
- 26 search testing scenarios were documented through
  32 verification checks.
- Temporary local image storage was verified.
- Initial AWS infrastructure configuration was verified.
- Docker Compose configuration and image building were
  successfully verified.
- Both application and PostgreSQL containers became healthy.
- Internal service communication and database port isolation
  were verified.
- Non-root application execution was verified.
- Both core user workflows were independently reproduced
  using Docker Compose.
- Two synthetic reports were retained with unchanged field
  values and timestamps after PostgreSQL container recreation.
- Independent local Compose verification was completed
  on 17 December 2026.

The independent Compose results are documented separately
from the original 67 local application verification checks.

Local container cooperation and database persistence
have been verified.

Complete AWS deployment, EBS-backed persistence and recovery,
protected S3 access, and the remaining mandatory cloud tests
are still pending.

The local verification results do not constitute successful
completion of all mandatory T1–T8 tests.

### Testing Documentation

- [Mandatory Test Plan](tests/test-plan.md)
- [Application Local Testing Results](tests/application-testing-results.md)
- [Milestone B Testing Results](tests/milestone-b-results.md)
- [Network Security Test Results](tests/network-security-results.md)
- [Milestone B Technical Checkpoint](docs/milestone-b-checkpoint.md)

### Supporting Evidence

- [Application Testing](evidence/milestone-b/application-testing/)
- [Search Testing](evidence/milestone-b/search-testing/)
- [Networking Evidence](evidence/milestone-b/networking/)
- [Milestone C Networking Evidence](evidence/milestone-c/networking/)
- [Independent Docker Compose Testing](evidence/milestone-b/compose-testing/)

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

Last updated: 17 December 2026.

### Completed and Verified

- Initial application architecture and database design.
- Local Flask reporting workflow.
- PostgreSQL schema and local database integration.
- Temporary local image storage.
- Search and retrieval workflow.
- Standalone local application testing and evidence collection.
- Initial EC2 and VPC infrastructure configuration.
- Infrastructure configuration verification.
- Mandatory T1–T8 test plan.
- Initial Dockerfile and Docker Compose integration.
- Local multi-container application testing.
- Container health checks and log verification.
- Internal container networking and database port isolation.
- Non-root application runtime verification.
- Local Docker image optimization and size comparison.
- Local database persistence after container recreation.
- Local vertical slice demonstration.
- Independent Docker Compose reproduction.
- Independent Compose testing evidence and results.

### Pending Integration and Verification

- Amazon EBS integration and recovery testing.
- Amazon S3 integration and authorized image retrieval.
- Complete AWS application deployment.
- AWS network connectivity and IAM operation testing.
- Complete CLI and automation verification.
- Final mandatory T1–T8 test execution.
- Remaining engineering experiments and final cost evaluation.

### Milestone B Assessment

The local multi-container system and meaningful application
vertical slice have been independently verified.

Initial EC2 and VPC setup evidence is available.
Remaining access restrictions and technical risks
have been documented.

The Milestone B technical checkpoint requirements have
supporting implementation and verification evidence.

The documentation review has been completed, and the
project is ready for the technical checkpoint demonstration.

See [Milestone B Technical Checkpoint](docs/milestone-b-checkpoint.md)
for the detailed assessment.

The current local Docker Compose environment is not
the final AWS deployment.

All cloud activities remain subject to AWS Academy Learner Lab
restrictions and project requirements.

## Academic Notice

This project is developed for educational purposes as part
of the CSE363 Cloud Computing course.
