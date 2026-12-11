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
- Item image

Report metadata will be stored in PostgreSQL, while
uploaded images will be stored in Amazon S3.

### 2. Search and Retrieve Items

Users can search and filter existing reports by:

- Item name
- Report type
- Location

The application will retrieve report metadata from
PostgreSQL and provide controlled access to stored images.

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

```text
campus-lost-and-found/
├── app/
│   ├── templates/
│   └── static/
├── database/
├── scripts/
├── tests/
├── docs/
│   ├── proposal/
│   ├── architecture/
│   ├── research/
│   ├── aws/
│   ├── operations/
│   ├── cost/
│   ├── report/
│   └── demo/
├── evidence/
│   ├── milestone-a/
│   ├── milestone-b/
│   └── milestone-c/
├── .github/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

This structure represents the planned repository layout.
Implementation files will be added during development.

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

### Planned Prerequisites

- Git
- Docker Engine or Docker Desktop
- Docker Compose
- AWS CLI
- Authorized AWS Academy Learner Lab access

### Local Development

Local setup and execution instructions will be added
after the initial application implementation.

### AWS Deployment

AWS deployment instructions will be added after the
infrastructure and container configuration are completed.

## Testing and Verification

The project will include mandatory verification tests
covering:

- T1 — Application reachability
- T2 — Container cooperation
- T3 — Data persistence
- T4 — Storage protection
- T5 — Backup and recovery
- T6 — Security
- T7 — Automation
- T8 — Operational failure and recovery

Test plans, actual results, and supporting evidence
will be maintained in the tests and evidence directories.

## Engineering Research

Engineering decisions, alternative solutions, technical
trade-offs, and experimental measurements will be
documented in:

[Research Documentation](docs/research/)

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

The project is currently in its initial development stage.

Implementation, deployment, testing, and documentation
will be updated throughout the project milestones.

## Academic Notice

This project is developed for educational purposes as part
of the CSE363 Cloud Computing course.
