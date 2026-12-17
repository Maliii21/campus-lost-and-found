# Milestone B — Technical Checkpoint

## 1. Checkpoint Overview

- **Project:** Campus Lost-and-Found
- **Course:** CSE363 — Cloud Computing
- **Milestone:** B — Technical Checkpoint
- **Target:** Week 13
- **Related Issue:** #8
- **Prepared by:** Maryam Elhabal
- **Preparation date:** 14 December 2026
- **Status:** In progress — integration pending

This document summarizes the current implementation,
available verification evidence, remaining dependencies,
access restrictions, and technical risks for Milestone B.

It represents an initial checkpoint assessment rather
than confirmation of milestone completion.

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

| Checkpoint requirement | Current status | Supporting evidence or dependency |
|---|---|---|
| Working local multi-container system | Not yet runtime-verified | Compose startup and workflow tests remain |
| Initial Dockerfile | Implemented; build not tested | `Dockerfile` |
| Initial Compose file | Implemented; configuration validated | `compose.yaml` |
| EC2 setup evidence | Available | AWS configuration documentation and networking evidence |
| VPC setup evidence | Available | VPC, subnet, routing, and security group evidence |
| Vertical slice demonstration | Locally verified; Compose demonstration pending | Application testing results |
| Remaining access restrictions | Initially documented | AWS Academy Learner Lab restrictions |
| Remaining technical risks | Initially documented | Section 8 of this document |

The checkpoint cannot yet be marked as complete because
the required local multi-container system has not been
verified.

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
local development environment.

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

The current local application environment consists of:

- Flask running in a Python virtual environment.
- PostgreSQL running in an isolated Docker container.
- Temporary local filesystem image storage.

The application communicates successfully with
PostgreSQL in this environment.

The repository now includes a Dockerfile and Docker Compose
configuration for the Flask and PostgreSQL services. The
multi-container setup has not yet been built or runtime-tested,
so it does not yet provide verification evidence for the
required final local system.

## 5. Vertical Slice Demonstration

### 5.1. Demonstration Objective

Demonstrate that a user request reaches the application
and that meaningful application data can be created
and retrieved.

### 5.2. Locally Verified Workflow

The following workflow has been verified in the existing
local development environment:

1. A user opens the reporting page.
2. The user submits a synthetic Lost or Found report.
3. Flask validates the submitted data.
4. PostgreSQL stores the report.
5. The application returns a successful response.
6. The user opens the search page.
7. The user enters search or filter criteria.
8. Flask retrieves matching records from PostgreSQL.
9. The matching reports are displayed.

Existing local testing verified report creation,
database storage, report retrieval, and filtering.

### 5.3. Demonstration Evidence

- [Application Testing Results](../tests/application-testing-results.md)
- [Successful Lost Report Submission](../evidence/milestone-b/application-testing/04-lost-report-success.png)
- [Successful Found Report Submission](../evidence/milestone-b/application-testing/05-found-report-success.png)
- [PostgreSQL Record Verification](../evidence/milestone-b/application-testing/06-postgresql-records-verification.png)
- [Retrieved Reports](../evidence/milestone-b/search-testing/02-all-reports.png)
- [Item Name Search](../evidence/milestone-b/search-testing/03-search-by-name.png)
- [Combined Search Filters](../evidence/milestone-b/search-testing/09-combined-filters.png)

### 5.4. Remaining Demonstration Requirement

The same reporting and retrieval workflow must be
demonstrated using the integrated Docker Compose
environment.

The current local verification is supporting evidence
and does not replace the required multi-container
demonstration.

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

### 6.2. Mandatory Project Tests

The mandatory T1–T8 test plan has been prepared and
mapped to technical requirements R1–R8.

Complete mandatory test execution remains pending.

The existing local application results and infrastructure
verification provide supporting evidence but do not
establish successful completion of all mandatory tests.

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
| Docker integration delay | Required local multi-container checkpoint cannot be completed | Coordinate Issue #6 integration |
| Application and database configuration mismatch | Container communication may fail | Verify service names, environment variables, and logs |
| Database port exposure | Database may become externally accessible | Verify internal networking and unpublished database port |
| Incorrect persistent storage configuration | Database records may be lost after recreation | Verify persistence using synthetic records |
| S3 interface integration incomplete | Protected image upload and retrieval remain unavailable | Coordinate storage integration under Issue #5 |
| IAM permission limitations | Required storage or recovery operations may be denied | Verify permitted operations and document actual restrictions |
| EC2 session interruption or IP change | Application endpoint may become unavailable | Follow the documented EC2 restart procedure |
| Incomplete network connectivity evidence | Security requirements remain unverified | Perform actual allowed and blocked connection tests |
| Incomplete recovery verification | Cloud data recovery remains unproven | Complete EBS backup and recovery testing |

The risks listed above include current dependencies
and potential technical problems.

Potential risks are not recorded as confirmed defects
unless supported by actual test results.

## 9. Remaining Checkpoint Activities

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
- [ ] Build and start the local multi-container system.
- [ ] Verify application and database communication.
- [ ] Verify container status, health, and logs.
- [ ] Verify that the database port is not published.
- [ ] Verify database persistence after container recreation.
- [ ] Demonstrate the vertical slice using Docker Compose.
- [ ] Update testing results with actual integration evidence.
- [ ] Review remaining restrictions and technical risks.
- [ ] Finalize the checkpoint assessment.

## 10. Contribution and Documentation References

Individual technical contributions, related issues,
commits, and supporting evidence are recorded in:

- [Contribution Log](contribution-log.md)

Project setup and current implementation status:

- [Project README](../README.md)

## 11. Checkpoint Conclusion

The project currently demonstrates functional local
reporting and retrieval workflows, PostgreSQL integration,
temporary local image storage, and documented application
testing results.

Initial EC2 and VPC configuration evidence is available.

The mandatory test plan, initial testing summary, and
local development documentation have been prepared.

The required local multi-container system and integrated
vertical slice demonstration remain pending.

Milestone B must remain in progress until the remaining
checkpoint requirements have been implemented, verified,
and documented.

## 12. Reference

- CSE363 Cloud Computing Project specification —
  Milestone B: Technical checkpoint (Week 13).
- GitHub Issue #8 — Search, Retrieval and Testing.
- Related implementation and infrastructure documentation
  maintained in the project repository.
