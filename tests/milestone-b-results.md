# Milestone B — Testing Results

## 1. Overview

- **Project:** Campus Lost-and-Found
- **Course:** CSE363 — Cloud Computing
- **Milestone:** B — Technical Checkpoint
- **Related Issues:** #3, #4, #8
- **Prepared by:** Maryam Elhabal
- **Preparation date:** 14 December 2026
- **Application testing dates:** 12–13 December 2026
- **Infrastructure verification date:** 12 December 2026
- **Test data:** Synthetic data only
- **Document status:** Initial results — integration testing pending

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
| NET-05 | Database container has no host port mapping | Pending Compose integration |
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
| T1 | Reachability | Local application workflows and EC2 configuration | Partial evidence |
| T2 | Container cooperation | Local Flask-to-PostgreSQL communication and server Docker installation | Pending Compose verification |
| T3 | Persistence | Existing records retained after restarting the same container | Pending recreation verification |
| T4 | Storage protection | Temporary local image storage only | Pending S3 integration |
| T5 | Recovery | Local database restart and recovery | Pending EBS recovery verification |
| T6 | Security | Network configuration and attached IAM instance profile | Partial evidence |
| T7 | Automation | AWS infrastructure verification script output | Partial evidence |
| T8 | Operational failure | Local database failure diagnosis and recovery | Partial evidence |

No mandatory test is marked as fully passed in this
consolidated report.

Partial evidence indicates that related verification
activities have been completed, but the complete mandatory
test criteria have not yet been demonstrated.

## 6. Local Multi-container Testing

The Dockerfile and Docker Compose configuration are now present.
Runtime integration tests remain pending because the services
have not yet been built and started together.

| Verification | Status |
|---|---|
| Application Dockerfile | Implemented; not build-tested |
| Docker Compose configuration | Implemented; `docker compose config --quiet` passed; runtime unverified |
| Application container build | Not tested |
| Application and database service startup | Not tested |
| Internal Docker network communication | Not tested |
| Compose service status and health checks | Not tested |
| Application and database container logs | Not tested |
| Database port not published to the host | Not tested |
| Reporting workflow through Compose | Not tested |
| Search workflow through Compose | Not tested |
| Persistence after container recreation | Not tested |

The existing isolated PostgreSQL test container must not
be presented as the final multi-container deployment.

This section must be updated following actual Docker
Compose integration testing.

## 7. Current Limitations and Dependencies

| Limitation or dependency | Impact |
|---|---|
| Docker Compose integration pending | Final local multi-container verification cannot yet be completed |
| S3 integration pending | Protected image upload and retrieval remain unverified |
| EBS integration pending verification | Cloud database persistence remains unverified |
| Network connectivity results incomplete | Mandatory network security testing remains incomplete |
| IAM operation testing pending | Authorized and prohibited workload operations remain unverified |
| AWS application deployment pending verification | Complete deployed user workflows remain unverified |
| EBS backup and recovery pending | Mandatory recovery test remains incomplete |
| CLI and automation testing incomplete | Full automation requirement remains unverified |

Additional application testing limitations are documented
in the detailed application testing results.

AWS Academy Learner Lab restrictions must be recorded
when encountered. Any alternative verification method
must comply with the project requirements and applicable
approval conditions.

## 8. Remaining Verification Activities

- Complete local Docker Compose integration.
- Verify reporting and retrieval through the Compose deployment.
- Verify service status, health checks, logs, and networking.
- Verify that PostgreSQL has no published host port.
- Verify persistence after container recreation.
- Complete S3 and authorized image retrieval integration.
- Complete the mandatory AWS verification tests.
- Update actual results, execution dates, and evidence references.
- Resolve or document remaining integration defects and restrictions.

## 9. Conclusion

The reporting and search workflows are functional in the
tested local environment.

All 67 documented local application verification checks
passed, including 32 search-related checks.

The available AWS infrastructure evidence demonstrates
configuration verification of EC2, VPC, subnets, routing,
security groups, and the attached instance profile.

However, the current results do not establish successful
final Docker Compose integration, complete AWS application
deployment, EBS persistence and recovery, or protected
S3 object access.

Milestone B verification remains incomplete until the
required local multi-container testing and remaining
checkpoint activities are completed.

This document will be updated as additional verified
results become available.
