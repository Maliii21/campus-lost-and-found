# Milestone B — Testing Results

## 1. Overview

- **Project:** Campus Lost-and-Found
- **Course:** CSE363 — Cloud Computing
- **Milestone:** B — Technical Checkpoint
- **Related Issues:** #3, #4, #6, #8, #12
- **Prepared by:** Maryam Elhabal
- **Preparation date:** 14 December 2026
- **Application testing dates:** 12–13 December 2026
- **Infrastructure verification date:** 12 December 2026
- **Test data:** Synthetic data only
- **Local Compose testing date:** 17 December 2026
- **Local Compose implementation and initial verification:** Mohamed Ibrahim
- **Independent local Compose verification:** Maryam Elhabal
- **Last updated:** 17 December 2026
- **Document status:** Local Compose integration and independent reproduction verified; AWS integration pending

This document consolidates the available application testing
results and AWS infrastructure verification evidence for
Milestone B.

It summarizes completed verification activities, identifies
remaining tests, and records current integration dependencies
and limitations.

Detailed test procedures and original results remain in their
respective testing and evidence files.

## 2. Testing Environments

### 2.1. Local Application Environment

| Component | Configuration |
|---|---|
| Operating system | Windows |
| Python | 3.13.1 |
| Flask | 3.1.3 |
| psycopg2-binary | 2.9.13 |
| Docker Engine | 29.9.3 |
| PostgreSQL | 16.16 |
| Application endpoint | http://127.0.0.1:5000 |
| Database container | lostfound-test-db |
| Database host port | 5433 |
| Image storage | Temporary local filesystem |

Flask was executed locally using a Python virtual environment,
while PostgreSQL was executed in an isolated Docker container.

This environment does not represent the final Docker Compose
deployment.

### 2.2. AWS Infrastructure Environment

| Component | Recorded configuration |
|---|---|
| Cloud environment | AWS Academy Learner Lab |
| Region | us-east-1 |
| Availability Zone | us-east-1a |
| EC2 instance type | t3.small |
| VPC CIDR | 10.0.0.0/16 |
| Public subnet | 10.0.1.0/24 |
| Private subnet | 10.0.2.0/24 |
| Instance profile | LabInstanceProfile |
| Server Docker version | 25.0.14 |
| Server Docker Compose version | v2.29.7 |

The AWS configuration is based on the infrastructure verification
output and networking evidence documentation provided by Catherine Adel.

These results describe the recorded infrastructure state at
the time of verification and do not establish its current
availability.

### 2.3. Independent Local Docker Compose Environment

| Component | Configuration |
|---|---|
| Operating system | Windows |
| Docker Engine | 29.9.3 |
| Docker Compose | v5.7.0 |
| Application base image | python:3.13-slim |
| Application server | Gunicorn 23.0.0 |
| PostgreSQL | 16.16 |
| Application container | campus-lost-and-found-app-1 |
| Database container | campus-lost-and-found-db-1 |
| Application endpoint | http://127.0.0.1:5000 |
| Internal database endpoint | db:5432 |
| Database host port | Not published |
| Docker network | campus-lost-and-found_app-network |
| Database volume | campus-lost-and-found_postgres_data |
| Uploads volume | campus-lost-and-found_uploads_data |
| Application runtime user | UID 10001 (app) |
| Verified source commit | b9f4e2f |

The independent verification was performed by Maryam Elhabal
on 17 December 2026 following the merge of Pull Request #23.

The documented Compose setup was reproduced without modifying
the application source code, Dockerfile, or Compose configuration.

A new local environment file and named volumes were used.
The previous standalone testing container and its data
were preserved.

## 3. Local Application Testing Results

**Tested by:** Maryam Elhabal

| Testing area | Documented checks | Passed | Failed |
|---|---:|---:|---:|
| Frontend testing | 5 | 5 | 0 |
| Server-side validation | 8 | 8 | 0 |
| PostgreSQL integration | 8 | 8 | 0 |
| Database failure and recovery | 8 | 8 | 0 |
| Temporary local image storage | 6 | 6 | 0 |
| Direct database search | 9 | 9 | 0 |
| Functional search | 13 | 13 | 0 |
| Search input validation | 4 | 4 | 0 |
| Search database failure and recovery | 4 | 4 | 0 |
| Responsive search interface | 2 | 2 | 0 |
| **Total** | **67** | **67** | **0** |

All 67 documented verification checks passed in the tested
local environment.

Some checks verify different aspects of the same test scenario.
The total therefore represents verification checks rather than
67 independent test scenarios.

Search and retrieval testing included 26 test scenarios
documented through 32 verification checks.

### 3.1. Reporting Workflow

The following functionality was verified:

- Home and reporting page accessibility.
- Required report fields and optional image input.
- Server-side input validation.
- Successful Lost and Found report submission.
- PostgreSQL connectivity and record storage.
- Database schema and constraints.
- Successful submission redirects.
- Database failure handling.

**Result:** PASS in the tested local environment.

### 3.2. Search and Retrieval Workflow

The following functionality was verified:

- Retrieval of existing reports.
- Item name search.
- Case-insensitive partial matching.
- Lost and Found report type filtering.
- Location filtering.
- Category filtering.
- Combined search filters.
- Empty search results.
- Clearing active filters.
- Report information display.
- Search input validation.
- Responsive interface presentation.
- Database failure handling and recovery.

Parameterized database queries were used. One SQL injection
test input was verified without unintended query results.

This individual test does not constitute comprehensive
application security testing.

**Result:** PASS in the tested local environment.

### 3.3. Temporary Image Storage

The following functionality was verified:

- Successful local image storage.
- Consistency between the stored file and database image key.
- Report submission without an image.
- Unsupported file rejection.
- Image storage failure handling.
- Temporary image cleanup following a simulated database failure.

**Result:** PASS for temporary local image storage only.

Amazon S3 integration and authorized image retrieval remain
pending. The search interface currently displays image
placeholders.

### 3.4. Database Failure and Recovery

The isolated PostgreSQL container was stopped to simulate
database connection failure.

The application returned HTTP 500 responses, displayed
user-friendly error messages, and recorded database
connection errors in the application logs.

Following restart of the same PostgreSQL container,
database readiness and retrieval of existing records
were verified.

**Result:** PASS for the tested local failure and recovery
scenarios.

Container recreation and Amazon EBS persistence were not
verified by these tests.

Successful report submission after database recovery was
not independently retested.

### 3.5. Application Evidence

Detailed results:

- [Application Local Testing Results](application-testing-results.md)

Supporting evidence:

- [Application Testing Evidence](../evidence/milestone-b/application-testing/)
- [Search Testing Evidence](../evidence/milestone-b/search-testing/)

The application testing document references 10 reporting
and local storage screenshots and 17 search testing
screenshots.

## 4. AWS Infrastructure Verification

**Verified by:** Catherine Adel

**Verification date:** 12 December 2026

The available infrastructure verification output records
the following results.

| Verification | Recorded result |
|---|---|
| EC2 instance running | Verified |
| EC2 instance in public subnet | PASS |
| EC2 instance type is t3.small | PASS |
| IAM instance profile attached | PASS |
| VPC CIDR is 10.0.0.0/16 | PASS |
| Public and private subnet configuration | Verified |
| Internet Gateway attached | PASS |
| Public route table has default route to IGW | PASS |
| Private route table has no IGW or NAT route | PASS |
| No NAT Gateway in the VPC | PASS |
| No security group inbound rule covers port 5432 | PASS |
| SSH restricted to administrator source address | PASS |

The networking evidence documentation also records authorized
SSH access and installation of Docker, Docker Compose,
and Git on the EC2 server.

### 4.1. Infrastructure Evidence

- [Milestone B Networking Evidence](../evidence/milestone-b/networking/)
- [Milestone C Networking Evidence](../evidence/milestone-c/networking/)
- [Infrastructure Verification Output](../evidence/milestone-c/networking/infra-verification.txt)
- [Networking Evidence Index](../evidence/milestone-b/networking/README.md)
- [AWS Configuration Documentation](../docs/aws/)

The available infrastructure evidence supports configuration
verification. It does not independently demonstrate that
the complete application is deployed and reachable.

### 4.2. Network Security Testing Status

| Test ID | Verification | Current assessment |
|---|---|---|
| NET-01 | Allowed application access on port 5000 | Pending connectivity evidence |
| NET-02 | Blocked external PostgreSQL access | Pending connectivity evidence |
| NET-03 | Blocked unauthorized SSH access | Pending connectivity evidence |
| NET-04 | No inbound rule for PostgreSQL port 5432 | Configuration verified |
| NET-05 | Database container has no host port mapping | PASS locally; AWS deployment verification pending |
| NET-06 | Private subnet has no IGW route | Configuration verified |

The existing network security results file contains
planned tests but does not yet contain completed
actual-result entries.

Source:

- [Network Security Test Results](network-security-results.md)

Configuration verification must not be treated as a
substitute for actual allowed and blocked connection tests.

## 5. Mandatory Test Coverage

The mandatory project test plan is maintained in:

- [Project Test Plan](test-plan.md)

| Test ID | Required test | Available supporting evidence | Current assessment |
|---|---|---|---|
| T1 | Reachability | Local application endpoints returned HTTP 200; EC2 configuration verified separately | Partial; deployed AWS endpoint pending |
| T2 | Container cooperation | Independent Compose build, healthy services, internal communication, reporting, search, logs, and database port isolation | PASS for local Compose; AWS deployment remains separate |
| T3 | Persistence | Two synthetic reports retained with unchanged field values and timestamps after PostgreSQL container recreation | PASS locally; mandatory EBS-backed AWS persistence remains pending |
| T4 | Storage protection | Temporary local image storage only | Pending S3 integration |
| T5 | Recovery | Local database restart and recovery | Pending EBS recovery verification |
| T6 | Security | Network configuration, attached IAM instance profile, local database port isolation, and non-root application runtime | Partial; AWS connectivity and IAM operation tests pending |
| T7 | Automation | AWS infrastructure verification script output | Partial evidence |
| T8 | Operational failure | Local database failure recovery and app stop/start recovery logs | Partial; AWS failure/recovery demonstration remains pending |

T2 is passed for the local Compose scope. The remaining mandatory
tests are partial or pending because AWS deployment, EBS, S3, IAM, and
recovery requirements have not all been demonstrated.

Partial evidence indicates that related verification
activities have been completed, but the complete mandatory
test criteria have not yet been demonstrated.

## 6. Local Multi-container Testing

### 6.1. Initial Docker Compose Verification

**Tested by:** Mohamed Ibrahim

**Verification date:** 17 December 2026

**Integration reference:** Pull Request #23

The Dockerfile and Docker Compose stack were built and tested locally
on 17 December 2026. A synthetic report was submitted, retrieved, and
verified after PostgreSQL container recreation in an isolated Compose
project. This verifies local Compose integration only; it does not
verify EC2 or EBS deployment.

| Verification | Status |
|---|---|
| Application Dockerfile | Built successfully; app runs as UID 10001 |
| Docker Compose configuration | `docker compose config --quiet` passed |
| Application container build | PASS |
| Application and database service startup | PASS; both services became healthy |
| Internal Docker network communication | PASS; app submitted and searched a report through PostgreSQL |
| Compose service status and health checks | PASS |
| Application and database container logs | Available with `docker compose logs`; not retained as evidence |
| Database port not published to the host | PASS; no host binding shown for PostgreSQL |
| Reporting workflow through Compose | PASS; synthetic report submitted |
| Search workflow through Compose | PASS; submitted report retrieved |
| Persistence after container recreation | PASS; report remained searchable after recreating PostgreSQL |
| App service recovery after stop/start | PASS; app returned healthy and home and search returned HTTP 200 |
| Restart logs | Captured in `evidence/milestone-c/docker-recovery/service-restart-recovery-2026-12-17.log` |

The persistence check used a disposable Compose project and synthetic
data. Its containers and named volumes were removed after verification.
The app stop/start recovery check used the main local stack; PostgreSQL
was not stopped and no existing database records were changed.

### 6.2. Independent Docker Compose Verification

**Tested by:** Maryam Elhabal

**Verification date:** 17 December 2026

**Related issues:** #6 and #8

**Source commit:** b9f4e2f

**Test data:** Synthetic reports only

The documented Docker Compose setup was independently reproduced
following the integration of Pull Request #23.

#### 6.2.1. Configuration and Startup Verification

| Verification | Actual result | Status |
|---|---|---|
| Environment configuration | Local .env created from .env.example | PASS |
| Git exclusion | .env ignored and .env.example tracked | PASS |
| Docker build exclusions | Environment files, credentials, local data, and unnecessary files excluded by configuration | PASS |
| Compose configuration validation | Exit code 0 | PASS |
| Application image build | Build completed in 34.8 seconds | PASS |
| Application service startup | Gunicorn started successfully | PASS |
| PostgreSQL service startup | PostgreSQL 16.16 initialized successfully | PASS |
| Database schema initialization | CREATE TABLE recorded in startup logs | PASS |
| Container health checks | Both services healthy | PASS |
| PostgreSQL readiness | Accepting connections | PASS |
| Non-root application runtime | UID and GID 10001 | PASS |
| Internal Docker network | Both services connected to app-network | PASS |
| Database host port isolation | HostConfig.PortBindings returned {} | PASS |
| Named volumes | Database and uploads volumes created | PASS |
| Container logs | Application and database logs inspected | PASS |
| Home endpoint | HTTP 200 | PASS |
| Reporting endpoint | HTTP 200 | PASS |
| Search endpoint | HTTP 200 | PASS |

The PostgreSQL initialization logs contained a warning regarding
trust authentication for local connections. This did not prevent
successful database initialization or application operation.

The database was not published to a host port. This verification
does not replace the final AWS network security tests.

#### 6.2.2. Reporting and Search Verification

| Test | Input or operation | Actual result | Status |
|---|---|---|---|
| Lost report submission | Compose Test Black Backpack | Report ID 1 created | PASS |
| Found report submission | Compose Test Blue Notebook | Report ID 2 created | PASS |
| Database record verification | Query reports table | Both records stored correctly | PASS |
| Retrieve all reports | No filters | Two reports displayed | PASS |
| Item name search | Backpack | One matching Lost report | PASS |
| Report type filter | Found | One matching Found report | PASS |
| Combined filters | Notebook, Found, University Library | One matching report | PASS |
| Empty search results | T-shirt | Zero reports and a friendly message | PASS |

The successful reporting and retrieval workflows demonstrate
functional communication between the application and PostgreSQL
services through the internal Docker network.

Both reports were submitted without images. Image upload
permissions and image volume persistence were not independently
retested during this verification.

#### 6.2.3. Database Persistence Verification

The PostgreSQL container was recreated using:

    docker compose up -d --no-deps --force-recreate db

The existing PostgreSQL named volume was retained.

| Verification | Actual result | Status |
|---|---|---|
| Original container ID | ab019dc9e3de | Recorded |
| Replacement container ID | d219af7169b8 | Recorded |
| Container identity changed | True | PASS |
| Database health after recreation | Healthy | PASS |
| Application service continuity | Application remained running and healthy | PASS |
| Records before recreation | 2 | Recorded |
| Records after recreation | 2 | PASS |
| Record IDs | 1 and 2 retained | PASS |
| Stored field values | Unchanged | PASS |
| Original creation timestamps | Unchanged | PASS |
| Search endpoint after recreation | HTTP 200 | PASS |

The original creation timestamps were retained:

- Report 1: 2026-12-17 15:59:17.047738+00
- Report 2: 2026-12-17 16:00:05.623174+00

Both synthetic reports remained stored after the database
container was replaced.

**Result:** PASS for local named-volume database persistence.

This result does not demonstrate Amazon EBS-backed persistence
or EBS backup and recovery.

#### 6.2.4. Independent Verification Evidence

Evidence directory:

[Independent Compose Testing Evidence](../evidence/milestone-b/compose-testing/)

| Evidence | Verification |
|---|---|
| [01](../evidence/milestone-b/compose-testing/01-compose-build-startup.png) | Image build and service startup |
| [02](../evidence/milestone-b/compose-testing/02-compose-service-status.png) | Container health and named volumes |
| [03](../evidence/milestone-b/compose-testing/03-readiness-and-runtime-user.png) | Database readiness and non-root runtime |
| [04](../evidence/milestone-b/compose-testing/04-container-logs.png) | Application and database logs |
| [05](../evidence/milestone-b/compose-testing/05-network-isolation.png) | Internal network and database port isolation |
| [06](../evidence/milestone-b/compose-testing/06-application-reachability.png) | Application endpoint reachability |
| [07](../evidence/milestone-b/compose-testing/07-compose-lost-report-success.png) | Successful Lost report submission |
| [08](../evidence/milestone-b/compose-testing/08-compose-found-report-success.png) | Successful Found report submission |
| [09](../evidence/milestone-b/compose-testing/09-compose-postgresql-records.png) | Stored PostgreSQL records |
| [10](../evidence/milestone-b/compose-testing/10-compose-search-all.png) | Retrieval of all reports |
| [11](../evidence/milestone-b/compose-testing/11-compose-search-by-name.png) | Item name search |
| [12](../evidence/milestone-b/compose-testing/12-compose-filter-by-type.png) | Report type filtering |
| [13](../evidence/milestone-b/compose-testing/13-compose-combined-filters.png) | Combined search filters |
| [14](../evidence/milestone-b/compose-testing/14-compose-empty-results.png) | Empty search results |
| [15](../evidence/milestone-b/compose-testing/15-compose-database-persistence.png) | Database container recreation and retained records |
| [16](../evidence/milestone-b/compose-testing/16-compose-search-after-recreation.png) | Search interface after database recreation |

#### 6.2.5. Independent Verification Assessment

The independent local reproduction of the Docker Compose
setup was completed successfully.

The application image was built, both services became healthy,
and the reporting and retrieval workflows operated correctly.

Database records were retained following PostgreSQL container
recreation without removing the persistent volume.

No application source code or container configuration changes
were required during independent verification.

The original standalone application testing results remain
separate from these Compose verification results.

AWS deployment, EBS integration, S3 integration, and the
remaining mandatory cloud tests are outside the scope of
this local verification.

## 7. Current Limitations and Dependencies

| Limitation or dependency | Impact |
|---|---|
| AWS application deployment pending | Complete deployed user workflows remain unverified |
| EBS integration pending | EBS-backed database persistence remains unverified |
| S3 integration pending | Protected image upload, retrieval, and versioning remain unverified |
| Network connectivity results incomplete | Mandatory AWS network security testing remains incomplete |
| IAM operation testing pending | Authorized and prohibited workload operations remain unverified |
| EBS backup and recovery pending | Mandatory recovery test remains incomplete |
| CLI and automation testing incomplete | Full automation requirement remains unverified |
| Independent Compose image upload not retested | Image upload permissions and image volume persistence were not verified during this run |

Additional application testing limitations are documented
in the detailed application testing results.

AWS Academy Learner Lab restrictions must be recorded
when encountered. Any alternative verification method
must comply with the project requirements and applicable
approval conditions.

## 8. Remaining Verification Activities

Independent reproduction of the local Docker Compose setup
was completed on 17 December 2026.

The remaining verification activities are:

- Complete S3 and authorized image retrieval integration.
- Complete AWS application deployment.
- Verify EBS-backed database persistence and recovery.
- Complete the mandatory AWS network and IAM verification tests.
- Complete CLI and automation verification.
- Complete the AWS operational failure and recovery demonstration.
- Update actual results, execution dates, and evidence references.
- Resolve or document remaining integration defects and restrictions.

## 9. Conclusion

The reporting and search workflows are functional in the
tested local application and Docker Compose environments.

All 67 previously documented local application verification
checks passed, including 32 search-related checks.

The initial Docker Compose implementation and verification
were completed by Mohamed Ibrahim.

Independent reproduction by Maryam Elhabal on 17 December 2026
confirmed successful image building, healthy container startup,
internal service communication, database port isolation,
non-root application execution, and functional reporting
and retrieval workflows.

Both synthetic database records were retained with unchanged
field values and timestamps following PostgreSQL container
recreation.

The local Docker Compose integration and meaningful application
vertical slice have therefore been independently verified.

The available AWS infrastructure evidence demonstrates
configuration verification of EC2, VPC, subnets, routing,
security groups, and the attached instance profile.

These results do not establish complete AWS application
deployment, EBS-backed persistence and recovery, or protected
S3 object access.

The remaining Milestone B checkpoint activities and final
cloud verification requirements must be assessed separately.

This document will be updated as additional verified
results become available.
