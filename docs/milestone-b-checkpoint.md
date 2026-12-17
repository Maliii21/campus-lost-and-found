# Milestone B — Technical Checkpoint

## 1. Checkpoint Overview

- **Project:** Campus Lost-and-Found
- **Course:** CSE363 — Cloud Computing
- **Milestone:** B — Technical Checkpoint
- **Target:** Week 13
- **Related Issues:** #6, #8
- **Prepared by:** Maryam Elhabal
- **Preparation date:** 14 December 2026
- **Last updated:** 17 December 2026
- **Status:** Technical checkpoint requirements verified

This document records the technical checkpoint assessment
following successful local Docker Compose integration
and independent verification on 17 December 2026.

Final AWS deployment and mandatory cloud verification
remain part of the subsequent integration activities.

## 2. Course Checkpoint Requirements

According to the CSE363 Cloud Computing Project
specification, Milestone B requires:

- A working local multi-container system.
- An initial Dockerfile.
- An initial Docker Compose file.
- Evidence of EC2 and VPC setup.
- A small vertical slice demonstration in which a user
  request reaches the application and data can be
  created or retrieved.
- Identification of remaining access restrictions
  and technical risks.

## 3. Current Checkpoint Assessment

| Checkpoint requirement | Current status | Supporting evidence |
|---|---|---|
| Working local multi-container system | Independently verified | Healthy application and PostgreSQL services |
| Initial Dockerfile | Completed and verified | `Dockerfile` |
| Initial Compose file | Completed and verified | `compose.yaml` |
| EC2 setup evidence | Available and reviewed | AWS configuration documentation and networking evidence |
| VPC setup evidence | Available and reviewed | VPC, subnet, routing, and security group evidence |
| Vertical slice demonstration | Independently verified | Successful reporting and retrieval through Docker Compose |
| Remaining access restrictions | Documented | Section 7 of this document |
| Remaining technical risks | Reviewed and documented | Section 8 of this document |

The initial Docker Compose implementation and verification
were completed by Mohamed Ibrahim.

Independent reproduction was completed by Maryam Elhabal
on 17 December 2026 following the merge of Pull Request #23.

The local multi-container system, meaningful application
workflow, and local database persistence were verified
without modifying the application or container configuration.

Supporting results:

- [Milestone B Testing Results](../tests/milestone-b-results.md)
- [Independent Compose Testing Evidence](../evidence/milestone-b/compose-testing/)

The listed technical checkpoint requirements have supporting
implementation or verification evidence.

Final AWS deployment and complete mandatory cloud testing
remain pending and are assessed separately.

## 4. Current Implementation

### 4.1. Application

The following application components have been implemented:

- Flask application factory.
- Home page and navigation.
- Lost and Found reporting interface.
- Server-side report validation.
- PostgreSQL database schema.
- Parameterized database insertion and retrieval.
- Search and filtering interface.
- Temporary local image storage.
- Application error handling.
- Responsive user interface.

Both core user workflows have been verified in the
standalone local development environment and independently
reproduced in the Docker Compose environment.

Application design:

- [Application Design](architecture/application-design.md)

### 4.2. AWS Infrastructure

The available infrastructure documentation and verification
evidence record:

- An Amazon Linux EC2 instance.
- A custom VPC with CIDR 10.0.0.0/16.
- A public subnet with CIDR 10.0.1.0/24.
- A private subnet with CIDR 10.0.2.0/24.
- An attached Internet Gateway.
- Public and private route table configuration.
- Security group configuration.
- Restricted SSH access.
- No security group inbound rule covering PostgreSQL
  port 5432.
- An attached LabInstanceProfile.
- Docker, Docker Compose, and Git installation.

Infrastructure implementation and evidence were provided
by Catherine Adel.

The recorded infrastructure configuration does not
establish that the complete application has been
deployed to EC2 or that the instance is currently
available.

Supporting documentation:

- [AWS Configuration](aws/)
- [AWS Automation Scripts](../scripts/aws/)
- [Milestone B Networking Evidence](../evidence/milestone-b/networking/)
- [Infrastructure Verification Output](../evidence/milestone-c/networking/infra-verification.txt)

### 4.3. Docker Integration

Initial application testing was performed using Flask
in a Python virtual environment and PostgreSQL in an
isolated Docker container.

Following Docker integration, the current local
multi-container environment consists of:

- A Flask application container using Python 3.13-slim.
- Gunicorn as the application server.
- A PostgreSQL 16 database container.
- A shared internal Docker bridge network.
- A persistent PostgreSQL named volume.
- A named volume for temporary local image storage.
- Environment-based application and database configuration.
- Service health checks and restart policies.
- A non-root application runtime using UID 10001.

The application port 5000 is published to the host.
The PostgreSQL port 5432 is not published.

Mohamed Ibrahim implemented and initially verified
the Docker Compose configuration.

Maryam Elhabal independently reproduced the setup
on 17 December 2026.

The independent verification confirmed:

- Successful application image building.
- Healthy application and database containers.
- Internal service communication.
- Successful reporting and search workflows.
- Database port isolation.
- Application and database log availability.
- Database persistence after container recreation.

Both synthetic reports were retained with unchanged
field values and timestamps after PostgreSQL container
recreation.

Supporting documentation:

- [Local Setup Guide](operations/local-setup.md)
- [Docker Troubleshooting](operations/docker-troubleshooting.md)
- [Docker Optimization](research/docker-optimization.md)
- [Milestone B Testing Results](../tests/milestone-b-results.md)

The current named-volume configuration verifies local
database persistence only. Amazon EBS-backed persistence
and Amazon S3 integration remain pending.

## 5. Vertical Slice Demonstration

### 5.1. Demonstration Objective

Demonstrate that a user request reaches the application
and that meaningful application data can be created
and retrieved.

### 5.2. Locally Verified Workflow

The following workflow has been verified in both the
standalone local development environment and the
Docker Compose environment:

1. A user opens the reporting page.
2. The user submits a synthetic Lost or Found report.
3. Flask validates the submitted data.
4. PostgreSQL stores the report.
5. The application returns a successful response.
6. The user opens the search page.
7. The user enters search or filter criteria.
8. Flask retrieves matching records from PostgreSQL.
9. The matching reports are displayed.

Independent Docker Compose testing confirmed successful
Lost and Found report submission, PostgreSQL record storage,
report retrieval, individual and combined search filters,
and empty search result handling.

Both synthetic reports remained available after PostgreSQL
container recreation.

### 5.3. Demonstration Evidence

- [Application Testing Results](../tests/application-testing-results.md)
- [Successful Lost Report Submission](../evidence/milestone-b/application-testing/04-lost-report-success.png)
- [Successful Found Report Submission](../evidence/milestone-b/application-testing/05-found-report-success.png)
- [PostgreSQL Record Verification](../evidence/milestone-b/application-testing/06-postgresql-records-verification.png)
- [Retrieved Reports](../evidence/milestone-b/search-testing/02-all-reports.png)
- [Item Name Search](../evidence/milestone-b/search-testing/03-search-by-name.png)
- [Combined Search Filters](../evidence/milestone-b/search-testing/09-combined-filters.png)

Independent Docker Compose demonstration evidence:

- [Healthy Compose Services](../evidence/milestone-b/compose-testing/02-compose-service-status.png)
- [Successful Lost Report](../evidence/milestone-b/compose-testing/07-compose-lost-report-success.png)
- [Successful Found Report](../evidence/milestone-b/compose-testing/08-compose-found-report-success.png)
- [PostgreSQL Records](../evidence/milestone-b/compose-testing/09-compose-postgresql-records.png)
- [Retrieved Reports](../evidence/milestone-b/compose-testing/10-compose-search-all.png)
- [Combined Search Filters](../evidence/milestone-b/compose-testing/13-compose-combined-filters.png)
- [Database Persistence](../evidence/milestone-b/compose-testing/15-compose-database-persistence.png)
- [Search After Recreation](../evidence/milestone-b/compose-testing/16-compose-search-after-recreation.png)

### 5.4. Demonstration Assessment

The local Docker Compose vertical slice was initially
verified by Mohamed Ibrahim and independently reproduced
by Maryam Elhabal on 17 December 2026.

Two synthetic reports were successfully created through
Flask, stored in PostgreSQL, and retrieved through the
search interface.

The records remained available following PostgreSQL
container recreation.

**Result:** PASS for the local vertical slice demonstration.

The deployed AWS application demonstration remains pending.

## 6. Testing Status

### 6.1. Completed Local Verification

| Testing area | Documented checks | Passed |
|---|---:|---:|
| Frontend testing | 5 | 5 |
| Server-side validation | 8 | 8 |
| PostgreSQL integration | 8 | 8 |
| Database failure and recovery | 8 | 8 |
| Temporary local image storage | 6 | 6 |
| Search and retrieval verification | 32 | 32 |
| **Total** | **67** | **67** |

The total represents documented verification checks,
not independent test scenarios.

Search and retrieval testing included 26 scenarios
documented through 32 verification checks.

Additional independent Docker Compose verification
was completed on 17 December 2026.

This verification covered configuration validation,
image building, service health, database readiness,
non-root application execution, internal networking,
database port isolation, reporting, retrieval, and
database persistence after container recreation.

These results are documented separately from the
67 original local application verification checks.

Detailed results and evidence are available in
[Milestone B Testing Results](../tests/milestone-b-results.md).

### 6.2. Mandatory Project Tests

The mandatory T1–T8 test plan has been prepared and
mapped to technical requirements R1–R8.

| Test ID | Current assessment |
|---|---|
| T1 | Local reachability verified; AWS endpoint verification pending |
| T2 | PASS for local Docker Compose cooperation |
| T3 | Local database persistence verified; EBS-backed persistence pending |
| T4 | Protected S3 storage and versioning pending |
| T5 | EBS backup and recovery verification pending |
| T6 | Partial security verification; AWS connectivity and IAM tests pending |
| T7 | Partial automation evidence available |
| T8 | Local failure and recovery evidence available; AWS demonstration pending |

The complete mandatory cloud test execution remains pending.

Successful local verification supports the technical
checkpoint but does not establish completion of the
final cloud implementation requirements.

### 6.3. Testing Documentation

- [Mandatory Test Plan](../tests/test-plan.md)
- [Application Local Testing Results](../tests/application-testing-results.md)
- [Milestone B Testing Results](../tests/milestone-b-results.md)
- [Network Security Test Results](../tests/network-security-results.md)

## 7. Remaining Access Restrictions

All cloud implementation and verification activities
must comply with AWS Academy Learner Lab restrictions.

| Restriction or condition | Required handling |
|---|---|
| Restricted IAM permissions | Use authorized identities and record permission limitations |
| Temporary lab credentials | Never commit credentials or store them in project files |
| Lab session expiration | Verify resource availability before deployment and testing |
| Possible public IP changes | Verify the current EC2 endpoint after restart |
| Restricted AWS operations | Record actual denied operations when encountered |
| Resource and budget limitations | Avoid unauthorized chargeable resources |
| Backup or recovery restrictions | Document limitations and obtain approval for alternatives when required |

These conditions describe applicable operating constraints
and potential restrictions.

They do not indicate that every listed restriction has
already been encountered during implementation.

## 8. Remaining Technical Risks

| Risk | Potential impact | Mitigation or required action |
|---|---|---|
| AWS application integration pending | Complete deployed workflows remain unverified | Coordinate EC2, storage, and Docker deployment activities |
| Application and database configuration mismatch | Communication may fail in the AWS environment | Reuse the verified local configuration and validate deployment settings |
| Database port exposure | Database may become externally accessible | Preserve verified Compose port isolation and perform AWS connectivity tests |
| Incorrect EBS storage configuration | Database records may be lost during cloud container recreation | Verify EBS mounting and database persistence before deployment acceptance |
| S3 interface integration incomplete | Protected image upload and retrieval remain unavailable | Complete and verify S3 integration |
| IAM permission limitations | Required storage or recovery operations may be denied | Verify permitted operations and document actual restrictions |
| EC2 session interruption or IP change | Application endpoint may become unavailable | Follow the documented EC2 restart procedure |
| Incomplete network connectivity evidence | AWS security requirements remain unverified | Perform actual allowed and blocked connection tests |
| Incomplete recovery verification | Cloud data recovery remains unproven | Complete EBS backup and recovery testing |

The risks listed above include current dependencies
and potential technical problems.

Potential risks are not recorded as confirmed defects
unless supported by actual test results.

## 9. Checkpoint Activities and Completion Status

- [x] Implement the local reporting workflow.
- [x] Implement the local search and retrieval workflow.
- [x] Perform initial local application testing.
- [x] Collect application testing evidence.
- [x] Review available EC2 and VPC setup evidence.
- [x] Prepare the mandatory T1–T8 test plan.
- [x] Prepare initial Milestone B testing results.
- [x] Update the initial README.
- [x] Integrate the initial Dockerfile.
- [x] Integrate the initial Docker Compose configuration.
- [x] Build and start the local multi-container system.
- [x] Verify application and database communication.
- [x] Verify container status, health, and logs.
- [x] Verify that the database port is not published.
- [x] Verify database persistence after container recreation.
- [x] Demonstrate the vertical slice using Docker Compose.
- [x] Independently reproduce the local Docker Compose setup.
- [x] Collect independent Compose verification evidence.
- [x] Update testing results with actual integration evidence.
- [x] Review remaining restrictions and technical risks.
- [x] Update the README with the verified Compose setup.
- [x] Update the contribution log with integration and testing contributions.
- [x] Finalize the checkpoint assessment.

Final AWS deployment, EBS and S3 integration, and complete
mandatory cloud testing remain subsequent integration
activities.

## 10. Contribution and Documentation References

Individual technical contributions, related issues,
commits, and supporting evidence are recorded in:

- [Contribution Log](contribution-log.md)

Project setup and current implementation status:

- [Project README](../README.md)

## 11. Checkpoint Conclusion

The project demonstrates functional reporting and
retrieval workflows, PostgreSQL integration, temporary
local image storage, and documented application testing.

The initial Dockerfile and Docker Compose configuration
have been implemented and successfully verified.

Independent verification by Maryam Elhabal on
17 December 2026 confirmed that the local multi-container
system can be reproduced successfully.

Both application and database services became healthy,
and meaningful user requests resulted in successful
report creation and retrieval.

The PostgreSQL database retained both synthetic reports
following container recreation.

Initial EC2 and VPC configuration evidence is available,
and remaining access restrictions and technical risks
have been reviewed and documented.

The technical checkpoint requirements listed in Section 2
have supporting implementation or verification evidence.

The documentation review has been completed.

The technical checkpoint requirements specified in
Section 7 of the CSE363 Cloud Computing Project
specification have been satisfied based on the
documented implementation and verification evidence.

The project is ready for the Milestone B technical
checkpoint demonstration.

Complete AWS application deployment, EBS-backed
persistence and recovery, protected S3 storage, and
the remaining mandatory cloud tests are not established
by this checkpoint assessment.

## 12. Reference

- CSE363 Cloud Computing Project specification —
  Milestone B: Technical checkpoint (Week 13).
- GitHub Issue #8 — Search, Retrieval and Testing.
- Related implementation and infrastructure documentation
  maintained in the project repository.
