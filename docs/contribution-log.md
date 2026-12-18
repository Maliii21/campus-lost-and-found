# Individual Contribution Log

## Campus Lost-and-Found
CSE363 — Cloud Computing Course Project

## 1. Purpose

This document records individual team contributions
throughout the project lifecycle.

Each contribution should be traceable to GitHub Issues,
commits, pull requests, implementation files, research,
test results, or other supporting evidence.

## 2. Team Members and Responsibilities

| Team Member | Assigned Role |
|---|---|
| Maryam Elhabal | Solution Architect / Researcher |
| Catherine Adel | AWS Compute & Networking |
| Omar Ali | Identity & Storage |
| Mohamed Ibrahim | Docker & Deployment |
| Andrew Gamal | Automation & Cost |
| Mahmoud Ahmed | Testing & Documentation |

Assigned responsibilities represent planned work,
not verified completed contributions.

## 3. Contribution Guidelines

- Record contributions throughout the project.
- Record only work that has actually been performed.
- Use the actual date of the contribution.
- Reference the relevant GitHub Issue.
- Include commit or pull request references when applicable.
- Include supporting documentation or test evidence.
- Identify individual responsibilities in collaborative work.
- Record technical research and engineering decisions.
- Document testing, troubleshooting, and peer reviews.
- Never include credentials or sensitive information.
- Ensure contribution records accurately reflect actual work.

## 4. Milestone A — Proposal and Architecture Approval

| Date | Member | Issue | Contribution | Commit / PR | Evidence |
| --- | --- | --- | --- | --- | --- |
| 2026-12-05 | Maryam Elhabal | #1 | Defined the project scope, problem statement, intended users, and key user workflows. | [730fd43](../../commit/730fd43) / #16 | [Proposal PDF](proposal/CloudProposal.pdf) |
| 2026-12-05 | Maryam Elhabal | #1 | Designed the initial AWS cloud architecture and selected the proposed technologies. | [2c5742f](../../commit/2c5742f) / #16 | [Architecture Diagram](architecture/initial-architecture.drawio) |
| 2026-12-05 | Maryam Elhabal | #1 | Prepared the project proposal and preliminary risk assessment. | [730fd43](../../commit/730fd43) / #16 | [Proposal PDF](proposal/CloudProposal.pdf) |
| 2026-12-05 | Maryam Elhabal | #1 | Reviewed and corrected the preliminary AWS cost estimate. | [730fd43](../../commit/730fd43) / #16 | [Proposal PDF](proposal/CloudProposal.pdf) |
| 2026-12-11 | Maryam Elhabal | #1 | Prepared and uploaded the public proposal and initial architecture deliverables. | [730fd43](../../commit/730fd43), [2c5742f](../../commit/2c5742f) / #16 | [Proposal](proposal/) and [Architecture](architecture/) |
| 2026-12-11 | Maryam Elhabal | #2 | Configured AWS Pricing Calculator estimates for EC2, EBS, snapshots, S3, data transfer, and public IPv4. | #18 | `evidence/milestone-a/cost-estimation/` |
| 2026-12-11 | Maryam Elhabal | #2 | Calculated the adjusted monthly infrastructure cost and compared conservative and alternative pricing scenarios. | #18 | `docs/cost/preliminary-cost-estimate.md` |
| 2026-12-11 | Maryam Elhabal | #2 | Identified hidden costs, budget risks, and cost optimization strategies. | #18 | `docs/cost/preliminary-cost-estimate.md` |
| 2026-12-11 | Maryam Elhabal | #2 | Prepared the preliminary cost estimation document, budget monitoring plan, and supporting pricing evidence. | #18 | `docs/cost/preliminary-cost-estimate.md` |



## 5. Milestone B — Technical Checkpoint

| Date | Member | Issue | Contribution | Commit / PR | Evidence |
|---|---|---|---|---|---|
| 2026-12-11 | Maryam Elhabal | #3 | Defined the application scope, target users, and functional requirements. | [bf9735e](../../commit/bf9735e) | [Application Design](architecture/application-design.md) |
| 2026-12-11 | Maryam Elhabal | #3 | Designed the reporting and search user workflows, application pages, and Flask routes. | [a6e00f2](../../commit/a6e00f2), [1c12806](../../commit/1c12806), [7534824](../../commit/7534824) | [Application Design](architecture/application-design.md) |
| 2026-12-11 | Maryam Elhabal | #3 | Designed the PostgreSQL database schema and defined PostgreSQL, Amazon EBS, and Amazon S3 storage responsibilities. | [5702ec8](../../commit/5702ec8) | [Database Design](architecture/application-design.md#7-database-design) |
| 2026-12-11 | Maryam Elhabal | #3 | Created the database entity relationship diagram and integrated it into the application design documentation. | [bef2e27](../../commit/bef2e27), [f2c2c13](../../commit/f2c2c13) | [Database ERD](architecture/database-erd.drawio), [ERD Image](architecture/database-erd.png) |
| 2026-12-11 | Maryam Elhabal | #3 | Implemented the PostgreSQL database initialization script with table definitions, constraints, and automatically generated identifiers and timestamps. | [6101452](../../commit/6101452) | [Database Initialization](../database/init.sql) |
| 2026-12-12 | Maryam Elhabal | #3 | Implemented the responsive home and reporting interfaces using Flask templates, HTML, CSS, and Bootstrap, including university logo integration. | [da9e6e2](../../commit/da9e6e2), [ea6c8ef](../../commit/ea6c8ef) | [Templates](../app/templates/), [Static Files](../app/static/) |
| 2026-12-12 | Maryam Elhabal | #3 | Implemented Flask application configuration, reporting routes, server-side input validation, image extension and size validation, and HTTP request size handling. | [276dc72](../../commit/276dc72) | [Application Configuration](../app/__init__.py), [Flask Routes](../app/routes.py) |
| 2026-12-12 | Maryam Elhabal | #3 | Integrated the reporting workflow with PostgreSQL using parameterized queries, transaction handling, report identifiers, and storage failure handling. Added a safeguard against saving reports with images before S3 integration is available. | [1c34d4e](../../commit/1c34d4e) | [Database Integration](../app/db.py), [Flask Routes](../app/routes.py) |
| 2026-12-12 | Maryam Elhabal | #3 | Performed local frontend testing, eight server-side validation tests, PostgreSQL integration testing, Lost and Found report submissions, and database failure and recovery testing using an isolated Docker container. Documented actual results and collected supporting evidence. | [e5a355c](../../commit/e5a355c) | [Testing Results](../tests/application-testing-results.md), [Testing Evidence](../evidence/milestone-b/application-testing/) |
| 2026-12-12 | Maryam Elhabal | #3 | Corrected duplicated application design documentation and documented the current implementation status, verified local testing results, and pending integration requirements. | [303d8bc](../../commit/303d8bc) | [Application Design](architecture/application-design.md#8-implementation-and-testing-status) |
| 2026-12-12 | Maryam Elhabal | #3 | Prepared initial engineering research notes covering three engineering decisions, feasible alternatives, comparison criteria, technical references, and a repeatable experiment plan. | [292da41](https://github.com/Maliii21/campus-lost-and-found/commit/292da41) | [Initial Research Notes](research/initial-research-notes.md) |
| 2026-12-12 | Maryam Elhabal | #3 | Implemented temporary local image storage, integrated image keys with PostgreSQL, handled storage failures and image cleanup, performed six local integration tests, and updated application documentation and testing evidence. | [e556ffa](https://github.com/Maliii21/campus-lost-and-found/commit/e556ffa) | [Storage Module](../app/storage.py), [Application Design](architecture/application-design.md#78-temporary-local-image-storage), [Testing Results](../tests/application-testing-results.md), [Testing Evidence](../evidence/milestone-b/application-testing/) |
| 2026-12-12 | Catherine Adel | #4 | Created the custom VPC (10.0.0.0/16) with one public and one private subnet, an Internet Gateway, and separate public and private route tables without a NAT Gateway, using AWS CLI scripts in the AWS Academy Learner Lab. | [c373dda](https://github.com/Maliii21/campus-lost-and-found/commit/c373dda), [16fee0d](https://github.com/Maliii21/campus-lost-and-found/commit/16fee0d) | [Network Script](../scripts/aws/01-create-network.sh), [VPC Configuration](aws/vpc-configuration.md) |
| 2026-12-12 | Catherine Adel | #4 | Configured the application security group (TCP 5000 for application access, SSH restricted to one administrator address, no inbound rule for PostgreSQL 5432) and documented and justified each rule. | [c373dda](https://github.com/Maliii21/campus-lost-and-found/commit/c373dda), [16fee0d](https://github.com/Maliii21/campus-lost-and-found/commit/16fee0d) | [Security Groups](aws/security-groups.md) |
| 2026-12-12 | Catherine Adel | #4 | Launched the t3.small Amazon Linux 2023 instance in the public subnet with the Learner Lab instance profile (LabRole) and IMDSv2, verified the instance status checks, and established restricted SSH access. | [c373dda](https://github.com/Maliii21/campus-lost-and-found/commit/c373dda), [16fee0d](https://github.com/Maliii21/campus-lost-and-found/commit/16fee0d) | [EC2 Launch Script](../scripts/aws/02-launch-ec2.sh), [EC2 Configuration](aws/ec2-configuration.md) |
| 2026-12-12 | Catherine Adel | #4 | Bootstrapped the server (system update, Docker Engine, Docker Compose plugin, Git), verified the installed versions and Docker with a test container, and documented reproducible installation commands and troubleshooting. | [c373dda](https://github.com/Maliii21/campus-lost-and-found/commit/c373dda), [16fee0d](https://github.com/Maliii21/campus-lost-and-found/commit/16fee0d) | [Bootstrap Script](../scripts/aws/bootstrap.sh), [Server Bootstrap](aws/server-bootstrap.md) |
| 2026-12-12 | Catherine Adel | #4 | Documented the EC2 configuration, the instance type and AMI selection rationale, and the AWS Academy Learner Lab constraints. | [16fee0d](https://github.com/Maliii21/campus-lost-and-found/commit/16fee0d), [ed5044e](https://github.com/Maliii21/campus-lost-and-found/commit/ed5044e) | [EC2 Configuration](aws/ec2-configuration.md) |
| 2026-12-12 | Catherine Adel | #4 | Captured sanitized evidence of the VPC, subnets, route tables, Internet Gateway, security group, EC2 status, authorized SSH access, and installed server software versions. | [ed5044e](https://github.com/Maliii21/campus-lost-and-found/commit/ed5044e), [e125e5b](https://github.com/Maliii21/campus-lost-and-found/commit/e125e5b) | [Networking Evidence](../evidence/milestone-b/networking/) |
| 2026-12-13 | Catherine Adel | #4 | Reported server readiness for Docker deployment to the team on the issue and requested deployment and EBS coordination. | [5d13e59](https://github.com/Maliii21/campus-lost-and-found/commit/5d13e59) | [Issue #4 Comment](https://github.com/Maliii21/campus-lost-and-found/issues/4#issuecomment-7662868982), [Server Bootstrap](aws/server-bootstrap.md) |
| 2026-12-13 | Maryam Elhabal | #8 | Implemented the PostgreSQL search and retrieval function using parameterized queries, case-insensitive partial matching, individual and combined filters, and chronological result ordering. | [8bbaca0](https://github.com/Maliii21/campus-lost-and-found/commit/8bbaca009f2600996460084f0fcbd6556f7be34c) | [Database Integration](../app/db.py) |
| 2026-12-13 | Maryam Elhabal | #8 | Implemented the Flask search route with server-side parameter validation, database error handling, and retrieval of matching reports. | [8bbaca0](https://github.com/Maliii21/campus-lost-and-found/commit/8bbaca009f2600996460084f0fcbd6556f7be34c) | [Flask Routes](../app/routes.py) |
| 2026-12-13 | Maryam Elhabal | #8 | Implemented the responsive Bootstrap search interface with search filters, report cards, empty-result messages, clear-filter functionality, and temporary image placeholders pending authorized S3 image retrieval. | [8bbaca0](https://github.com/Maliii21/campus-lost-and-found/commit/8bbaca009f2600996460084f0fcbd6556f7be34c) | [Search Template](../app/templates/search.html) |
| 2026-12-13 | Maryam Elhabal | #8 | Performed 26 local search test scenarios covering database retrieval, filtering, SQL injection input handling, server-side validation, database failure and recovery, and responsive presentation. Documented 32 verification checks and collected 17 supporting screenshots. | [8bbaca0](https://github.com/Maliii21/campus-lost-and-found/commit/8bbaca009f2600996460084f0fcbd6556f7be34c) | [Testing Results](../tests/application-testing-results.md#62-search-and-retrieval-testing), [Search Testing Evidence](../evidence/milestone-b/search-testing/) |
| 2026-12-14 | Maryam Elhabal | #8 | Updated the application design and testing documentation to reflect the implemented search workflow, verified local results, functional requirement status, limitations, and pending cloud integration requirements. | [8bbaca0](https://github.com/Maliii21/campus-lost-and-found/commit/8bbaca009f2600996460084f0fcbd6556f7be34c) | [Application Design](architecture/application-design.md), [Testing Results](../tests/application-testing-results.md) |
| 2026-12-14 | Maryam Elhabal | #8 | Prepared the mandatory T1–T8 project test plan, mapped tests to requirements R1–R8, defined testing objectives, prerequisites, inputs, procedures, expected results, evidence requirements, execution records, and AWS Academy Learner Lab restrictions. | [758981d](https://github.com/Maliii21/campus-lost-and-found/commit/758981d) | [Project Test Plan](../tests/test-plan.md) |
| 2026-12-14 | Maryam Elhabal | #8 | Consolidated Milestone B testing results, summarized 67 successful local verification checks, reviewed available AWS infrastructure evidence, and documented mandatory test coverage, integration dependencies, and remaining verification activities. | [cfec9b2](https://github.com/Maliii21/campus-lost-and-found/commit/cfec9b2) | [Milestone B Testing Results](../tests/milestone-b-results.md) |
| 2026-12-14 | Maryam Elhabal | #8 | Updated the project README with implemented user workflows, current repository structure, local development prerequisites, PostgreSQL and Flask startup instructions, testing references, and pending integration requirements. | [0702622](https://github.com/Maliii21/campus-lost-and-found/commit/0702622) | [Project README](../README.md) |
| 2026-12-14 | Maryam Elhabal | #8 | Prepared the initial Milestone B technical checkpoint document, assessed checkpoint requirements, documented locally verified workflows and infrastructure evidence, and identified remaining access restrictions, technical risks, and integration activities. | [d65d7e6](https://github.com/Maliii21/campus-lost-and-found/commit/d65d7e6) | [Milestone B Technical Checkpoint](milestone-b-checkpoint.md) |
| 2026-12-17 | Mohamed Ibrahim | #6 | Implemented the application Dockerfile, Docker Compose configuration, application dependencies, internal service networking, persistent named volumes, health checks, and restart policies. | [39f8a3f](https://github.com/Maliii21/campus-lost-and-found/commit/39f8a3f) / #23 | [Dockerfile](../Dockerfile), [Compose Configuration](../compose.yaml), [Dependencies](../requirements.txt) |
| 2026-12-17 | Mohamed Ibrahim | #6 | Performed initial local Docker Compose verification covering image building, service health, reporting, retrieval, database port isolation, and database persistence after container recreation. Documented reproducible setup and troubleshooting instructions. | [fe1bf23](https://github.com/Maliii21/campus-lost-and-found/commit/fe1bf23) / #23 | [Local Setup](operations/local-setup.md), [Docker Troubleshooting](operations/docker-troubleshooting.md), [Testing Results](../tests/milestone-b-results.md) |
| 2026-12-17 | Maryam Elhabal | #6, #8 | Independently reproduced the documented Docker Compose setup, verified configuration validation, image building, container health, database readiness, non-root execution, internal networking, database port isolation, and container logs without modifying application or container configuration. | [4e8dfd5](https://github.com/Maliii21/campus-lost-and-found/commit/4e8dfd5) | [Independent Compose Testing Results](../tests/milestone-b-results.md), [Compose Testing Evidence](../evidence/milestone-b/compose-testing/) |
| 2026-12-17 | Maryam Elhabal | #6, #8 | Independently verified Lost and Found report submission, PostgreSQL record storage, search, individual and combined filters, and empty-result handling. Verified that both synthetic records retained their original field values and timestamps after PostgreSQL container recreation. | [4e8dfd5](https://github.com/Maliii21/campus-lost-and-found/commit/4e8dfd5) | [Compose Testing Evidence](../evidence/milestone-b/compose-testing/), [Persistence Evidence](../evidence/milestone-b/compose-testing/15-compose-database-persistence.png) |
| 2026-12-17 | Maryam Elhabal | #6, #8 | Documented independent Docker Compose verification results, collected 16 supporting screenshots, updated mandatory test assessments, and distinguished verified local persistence from pending AWS storage integration. | [4e8dfd5](https://github.com/Maliii21/campus-lost-and-found/commit/4e8dfd5) | [Milestone B Testing Results](../tests/milestone-b-results.md), [Compose Testing Evidence](../evidence/milestone-b/compose-testing/) |
| 2026-12-17 | Maryam Elhabal | #8 | Updated the Milestone B technical checkpoint following successful independent Docker Compose verification, documented the completed vertical slice, reviewed remaining access restrictions and technical risks, and updated the checkpoint completion assessment. | [a6a4f44](https://github.com/Maliii21/campus-lost-and-found/commit/a6a4f44) | [Milestone B Technical Checkpoint](milestone-b-checkpoint.md) |
| 2026-12-17 | Maryam Elhabal | #6, #8 | Updated the project README with reproducible Docker Compose startup instructions, environment configuration safeguards, service verification commands, persistent volume handling, testing references, and current implementation status. | [8d2478e](https://github.com/Maliii21/campus-lost-and-found/commit/8d2478e) | [Project README](../README.md) |

## 6. Milestone C — Final Submission

| Date | Member | Issue | Contribution | Commit / PR | Evidence |
|---|---|---|---|---|---|
| 2026-12-12 | Catherine Adel | #10 | Ran the final infrastructure review with a read-only verification script covering instance placement, instance type, AMI, Availability Zone, VPC CIDR, subnets, Internet Gateway, route tables, absence of a NAT Gateway, and security group rules. All checks passed. | [f63b0f6](https://github.com/Maliii21/campus-lost-and-found/commit/f63b0f6) | [Verification Output](../evidence/milestone-c/networking/infra-verification.txt), [VPC Configuration](aws/vpc-configuration.md#3-verification-issue-10) |
| 2026-12-12 | Catherine Adel | #10 | Documented the security group validation results (no inbound rule for PostgreSQL 5432, SSH restricted to one administrator address) and marked the claims that depend on the deployed application as pending verification. | [f63b0f6](https://github.com/Maliii21/campus-lost-and-found/commit/f63b0f6), [95af59a](https://github.com/Maliii21/campus-lost-and-found/commit/95af59a) | [Security Groups](aws/security-groups.md) |
| 2026-12-12 | Catherine Adel | #10 | Verified the route table associations and subnet settings in the AWS console (public subnet associated with the public route table, private subnet associated with the private route table, Internet Gateway attached, no subnet left on the main route table), captured sanitized evidence, and added the results to the VPC verification table. | [7a29d20](https://github.com/Maliii21/campus-lost-and-found/commit/7a29d20), [b7172c4](https://github.com/Maliii21/campus-lost-and-found/commit/b7172c4) | [Association Evidence](../evidence/milestone-c/networking/), [VPC Configuration](aws/vpc-configuration.md#3-verification-issue-10) |
| 2026-12-17 | Mohamed Ibrahim | #12 | Implemented two Docker improvements using a slim Python base image and a non-root application runtime. Performed a comparable local image-size measurement, reducing the image size from approximately 1575.8 MiB to 193.4 MiB, an 87.7% reduction. Documented measurement procedures, benefits, and limitations. | [39f8a3f](https://github.com/Maliii21/campus-lost-and-found/commit/39f8a3f), [fe1bf23](https://github.com/Maliii21/campus-lost-and-found/commit/fe1bf23) / #23 | [Docker Image Optimization](research/docker-optimization.md), [Dockerfile](../Dockerfile) |
| 2026-12-17 | Mohamed Ibrahim | #12 | Performed a local application service stop/start recovery check, verified healthy service status and successful HTTP responses after recovery, and documented local troubleshooting and recovery procedures. AWS deployment and cloud recovery verification remain pending. | [fe1bf23](https://github.com/Maliii21/campus-lost-and-found/commit/fe1bf23) / #23 | [Docker Troubleshooting](operations/docker-troubleshooting.md), [Recovery Evidence](../evidence/milestone-c/docker-recovery/service-restart-recovery-2026-12-17.log) |
| 2026-12-17 | Maryam Elhabal | #9 | Evaluated EC2 deployment alternatives as architectural background and refined the formal engineering decision to compare t3.micro and t3.small using computing resources, estimated costs, documented infrastructure evidence, and course constraints. Justified the selected t3.small instance and documented its limitations. | [737fe60](../../commit/737fe60), [a407db1](../../commit/a407db1) | [Decision 01](research/decision-01.md), [Initial Research Notes](research/initial-research-notes.md), [EC2 Configuration](aws/ec2-configuration.md) |
| 2026-12-17 | Maryam Elhabal | #9 | Compared EBS-backed Docker named volumes and direct bind mounts, reviewed the current Compose storage configuration, and documented a provisional storage selection supported by local persistence evidence. Final AWS verification remains pending. | [ba65d2b](../../commit/ba65d2b) | [Decision 02](research/decision-02.md) |
| 2026-12-17 | Maryam Elhabal | #9 | Evaluated standard and slim Python Docker base images using Mohamed's measured optimization results and documented the evidence-based base image selection. | [aee6658](../../commit/aee6658) | [Decision 03](research/decision-03.md) |
| 2026-12-17 | Maryam Elhabal | #9 | Analyzed the documented Docker image-size experiment, verified reduction calculations, documented the experimental methodology, controlled variables, measured results, engineering implications, and limitations. | [e935bd2](../../commit/e935bd2) | [Experiment Results](research/experiment-results.md), [Original Measurement](research/docker-optimization.md) |
| 2026-12-18 | Omar Ali | #5, #11 | Verified the Learner Lab IAM role, workload credentials, allowed storage operations and restricted policy inspection. Prepared the IAM permission matrix and configuration documentation. | [d175c77](https://github.com/Maliii21/campus-lost-and-found/commit/d175c77) / [#26](https://github.com/Maliii21/campus-lost-and-found/pull/26) | [IAM Matrix](aws/iam-permission-matrix.md), [IAM Configuration](aws/iam-configuration.md) |
| 2026-12-18 | Omar Ali | #5, #11 | Provisioned and mounted an encrypted EBS volume, configured persistent mounting and PostgreSQL bind storage, and verified database persistence after container recreation and EC2 stop/start. | [d175c77](https://github.com/Maliii21/campus-lost-and-found/commit/d175c77) / [#26](https://github.com/Maliii21/campus-lost-and-found/pull/26) | [EBS Configuration](aws/ebs-configuration.md), [Persistence Tests](../tests/persistence-recovery-results.md) |
| 2026-12-18 | Omar Ali | #11 | Created an EBS snapshot, restored a separate recovery volume, verified the recovered PostgreSQL record and restarted the original database. | [d175c77](https://github.com/Maliii21/campus-lost-and-found/commit/d175c77) / [#26](https://github.com/Maliii21/campus-lost-and-found/pull/26) | [Backup and Restore](operations/backup-restore.md) |
| 2026-12-18 | Omar Ali | #5, #11 | Configured private S3 storage, versioning and encryption. Verified previous object version retrieval and anonymous access denial. | [d175c77](https://github.com/Maliii21/campus-lost-and-found/commit/d175c77) / [#26](https://github.com/Maliii21/campus-lost-and-found/pull/26) | [S3 Configuration](aws/s3-configuration.md), [Storage Tests](../tests/storage-security-results.md) |
| 2026-12-18 | Omar Ali | #11 | Integrated Boto3 image upload and presigned retrieval with Flask and PostgreSQL. Verified the deployed image workflow and matching database object keys. | [d175c77](https://github.com/Maliii21/campus-lost-and-found/commit/d175c77) / [#26](https://github.com/Maliii21/campus-lost-and-found/pull/26) | [Storage Module](../app/storage.py), [Storage Evidence](../evidence/milestone-c/storage/) |
| 2026-12-18 | Omar Ali | #5, #11 | Prepared storage plans, configuration documentation, backup and recovery procedures, test results and supporting evidence. | [d175c77](https://github.com/Maliii21/campus-lost-and-found/commit/d175c77) / [#26](https://github.com/Maliii21/campus-lost-and-found/pull/26) | [AWS Documentation](aws/), [Storage Evidence](../evidence/milestone-c/storage/) |

## 7. Collaborative Work

Record tasks involving multiple team members and
describe each member's individual contribution.

| Date | Task | Members | Individual Responsibilities | Evidence |
|---|---|---|---|---|
| 2026-12-17 | Docker Compose integration and independent verification (#6, #8) | Mohamed Ibrahim, Maryam Elhabal | Mohamed: implemented the Dockerfile and Compose configuration, performed initial verification, and documented setup and troubleshooting. Maryam: independently reproduced the setup, verified application workflows and database persistence, collected evidence, and updated project testing and checkpoint documentation. | [PR #23](https://github.com/Maliii21/campus-lost-and-found/pull/23), [Independent Verification Commit](https://github.com/Maliii21/campus-lost-and-found/commit/4e8dfd5), [Testing Results](../tests/milestone-b-results.md) |
| 2026-12-17 | Engineering research and Docker optimization measurement (#9, #12) | Mohamed Ibrahim, Maryam Elhabal | Mohamed: implemented the Docker optimization, performed the comparative image-size measurement, and documented the reproduction procedure. Maryam: analyzed the documented measurements, evaluated the engineering alternatives, documented the base image selection, and prepared the research experiment analysis. | [Original Measurement](research/docker-optimization.md), [Decision 03](research/decision-03.md), [Experiment Results](research/experiment-results.md) |

## 8. Peer Reviews

| Date | Reviewer | Author | Pull Request | Review Summary |
|---|---|---|---|---|
| 2026-12-17 | Maryam Elhabal | Mohamed Ibrahim | [#23](https://github.com/Maliii21/campus-lost-and-found/pull/23) | Reviewed Dockerfile and Compose implementation, service networking, persistent storage configuration, health checks, restart policies, non-root execution, optimization documentation, and local verification results. Identified independent reproduction as a remaining acceptance requirement and subsequently completed it. AWS deployment and final cloud integration remain pending. |

## 9. Individual Contribution Summary

Complete this section before the final submission
using verified contribution records.

| Team Member | Technical Contributions | Research / Documentation | Testing / Review | Evidence References |
|---|---|---|---|---|
| Maryam Elhabal | Project architecture, database design, Flask reporting, PostgreSQL integration, temporary local image storage, search and retrieval | Project proposal, preliminary cost estimation, application design, initial engineering research, mandatory test plan, README, Milestone B checkpoint documentation, three engineering decision records, and Docker optimization experiment analysis | 67 standalone local verification checks, independent Docker Compose reproduction, database persistence verification, evidence collection, Docker integration review, and engineering evidence analysis | Issues #1, #2, #3, #6, #8, and #9; [Application Design](architecture/application-design.md), [Application Testing](../tests/application-testing-results.md), [Milestone B Results](../tests/milestone-b-results.md), [Compose Evidence](../evidence/milestone-b/compose-testing/), [Checkpoint](milestone-b-checkpoint.md), [Decision 01](research/decision-01.md), [Decision 02](research/decision-02.md), [Decision 03](research/decision-03.md), [Experiment Results](research/experiment-results.md) |
| Catherine Adel | EC2 provisioning, VPC configuration, public and private subnets, routing, security groups, server bootstrap, and infrastructure automation scripts | EC2 and networking configuration, security group justification, server setup, and restart documentation | Infrastructure configuration verification, SSH access verification, server software verification, and sanitized evidence collection; deployed application connectivity tests pending | Issues #4 and #10; [AWS Configuration](aws/), [AWS Scripts](../scripts/aws/), [Milestone B Evidence](../evidence/milestone-b/networking/), [Milestone C Evidence](../evidence/milestone-c/networking/) |
| Omar Ali | IAM workload identity verification, EBS provisioning and persistent mounting, PostgreSQL EBS integration, snapshot and recovery, private S3 configuration, Boto3 integration, and presigned image retrieval | IAM permission matrix, IAM configuration, EBS and S3 storage plans, storage configuration, backup and restore procedures, and storage test documentation | IAM allowed and denied operations, container recreation persistence, EC2 stop/start persistence, snapshot restoration, S3 versioning, anonymous access denial, and deployed image upload and retrieval verification | Issues #5 and #11; [IAM Matrix](aws/iam-permission-matrix.md), [EBS Configuration](aws/ebs-configuration.md), [S3 Configuration](aws/s3-configuration.md), [Backup and Restore](operations/backup-restore.md), [Storage Tests](../tests/storage-security-results.md), [Persistence Tests](../tests/persistence-recovery-results.md), [Storage Evidence](../evidence/milestone-c/storage/) |
| Mohamed Ibrahim | Flask/PostgreSQL Docker Compose implementation, internal networking, persistent named volumes, health checks, restart policies, slim application image, and non-root runtime | Reproducible local setup, troubleshooting, Docker image optimization, and comparative image-size measurement | Initial local Compose workflow, database persistence, and manual app stop/start recovery verified; independent teammate reproduction completed by Maryam Elhabal on 17 December 2026; AWS deployment and cloud verification pending | Issues #6 and #12; [PR #23](https://github.com/Maliii21/campus-lost-and-found/pull/23), [Local Setup](operations/local-setup.md), [Testing Results](../tests/milestone-b-results.md), [Optimization](research/docker-optimization.md), [Independent Compose Evidence](../evidence/milestone-b/compose-testing/) |
| Andrew Gamal | Pending | Pending | Pending | Pending |
| Mahmoud Ahmed | Pending | Pending | Pending | Pending |

## 10. Final Verification

- [ ] All members have documented their contributions.
- [ ] Technical contributions are recorded for every member.
- [ ] GitHub Issue references are accurate.
- [ ] Commit and pull request references are verified.
- [ ] Supporting evidence is available.
- [ ] Collaborative contributions are clearly identified.
- [ ] No sensitive information is included.
- [ ] The contribution summary is consistent with the final report.
- [ ] All team members have reviewed their records.
