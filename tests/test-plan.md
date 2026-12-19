# Project Test Plan

## 1. Overview

- **Project:** Campus Lost-and-Found
- **Course:** CSE363 — Cloud Computing
- **Related Issue:** #8
- **Prepared by:** Maryam Elhabal
- **Preparation date:** 14 December 2026
- **Scope:** Milestone B and Milestone C
- **Test data:** Synthetic data only

This test plan defines the mandatory verification and demonstration tests specified in Section 8 of the CSE363 Cloud Computing Project requirements.

The plan covers tests T1–T8 and maps them to the relevant technical requirements R1–R8.

## 2. Testing Objectives

- Verify the deployed application and its core user workflows.
- Verify communication between Docker Compose services.
- Verify persistent data storage.
- Verify protected Amazon S3 object storage.
- Verify backup and recovery.
- Verify network boundaries and IAM permissions.
- Verify AWS CLI operations and reusable automation scripts.
- Verify operational failure diagnosis and recovery.

## 3. Testing Environments

### 3.1. Local Environment

- Flask application.
- PostgreSQL database.
- Docker and Docker Compose.
- Synthetic lost and found reports.

Local testing supports application development and integration verification but does not replace the required AWS deployment tests.

### 3.2. AWS Environment

- AWS Academy Learner Lab.
- Amazon EC2.
- Custom VPC and security groups.
- Docker Compose application deployment.
- Amazon EBS persistent storage.
- Private Amazon S3 bucket.
- Available IAM permissions and instance profile.
- AWS CLI and reusable scripts.

AWS testing must follow the available lab permissions, budget, and approved project restrictions.

## 4. Requirements Traceability

| Test ID | Required Test | Related Requirements |
|---|---|---|
| T1 | Reachability | R1, R2, R6 |
| T2 | Container cooperation | R6 |
| T3 | Persistence | R4, R6 |
| T4 | Storage protection | R3, R5 |
| T5 | Recovery | R4 |
| T6 | Security | R2, R3 |
| T7 | Automation | R7 |
| T8 | Operational failure | R6, R8 |

## 5. Mandatory Test Cases

### T1 — Reachability

**Goal:** Verify that a user can access the deployed EC2 application and complete a meaningful user workflow.

**Prerequisites:**

- Running EC2 instance.
- Configured application security group.
- Deployed Flask and PostgreSQL services.
- Available application endpoint.

**Test inputs:**

- Synthetic lost or found item report.
- Search criteria matching the submitted report.

**Test steps:**

1. Obtain the current EC2 application endpoint.
2. Open the application from a client browser.
3. Open the reporting page.
4. Submit a valid synthetic item report.
5. Open the search page.
6. Search for the submitted item.
7. Verify the retrieved report information.

**Expected output:**

The deployed application is reachable, the report is stored successfully, and the submitted report can be retrieved through the search workflow.

**Planned evidence:** Application endpoint, successful submission, search results, and supporting application logs.

### T2 — Container Cooperation

**Goal:** Verify communication between the Flask and PostgreSQL Docker Compose services.

**Prerequisites:**

- Application Dockerfile.
- Docker Compose configuration.
- Configured environment variables.
- Running application and database services.

**Test inputs:** Valid synthetic item report.

**Test steps:**

1. Build and start the Docker Compose services.
2. Run `docker compose ps`.
3. Verify the configured service health check.
4. Inspect application and database logs.
5. Submit a valid report through the application.
6. Verify the stored report in PostgreSQL.
7. Retrieve the report through the search interface.

**Expected output:**

Both services operate successfully, communicate through the configured Docker network, and support the reporting and retrieval workflows.

Service status, logs, and health check results are available.

**Planned evidence:** Compose service status, health check output, application and database logs, and successful report retrieval.

### T3 — Persistence

**Goal:** Verify that stored report data remains available after container recreation.

**Prerequisites:**

- Running Docker Compose deployment.
- Configured persistent PostgreSQL storage.
- Mounted Amazon EBS storage for final AWS verification.

**Test inputs:** Synthetic report with an identifiable item name and report ID.

**Test steps:**

1. Submit a synthetic report.
2. Record its identifier and stored values.
3. Verify the configured persistent storage.
4. Recreate the PostgreSQL container without deleting persistent data.
5. Wait until PostgreSQL is ready.
6. Retrieve the previously stored report.
7. Compare the retrieved values with the original values.

**Expected output:**

The original report remains available with unchanged data after container recreation.

**Planned evidence:** Original record, storage configuration, container recreation output, and retrieved record.

### T4 — Storage Protection

**Goal:** Verify Amazon S3 object version history and controlled object access.

**Prerequisites:**

- Private S3 bucket.
- Enabled S3 versioning.
- Configured authorized application access.
- Available S3 permissions.

**Test inputs:** Two synthetic image files uploaded as different versions of the same test object key.

**Test steps:**

1. Verify the bucket privacy and versioning configuration.
2. Upload the first test object version.
3. Upload the second version using the same object key.
4. List the available object versions.
5. Retrieve a previous version using an authorized method.
6. Verify controlled access to the object.
7. Attempt unauthorized public object access.

**Expected output:**

Multiple object versions are available, a previous version can be retrieved, authorized access succeeds, and unauthorized public access is denied.

**Planned evidence:** Bucket configuration, object version history, authorized retrieval, and denied public access.

### T5 — Recovery

**Goal:** Verify recovery of persistent data using an Amazon EBS snapshot and restore operation.

**Prerequisites:**

- Configured EBS data volume.
- Known synthetic records stored on the volume.
- Available snapshot and restore permissions.

**Test inputs:** Identifiable synthetic records stored before backup.

**Test steps:**

1. Record the original stored data.
2. Prepare the database and storage for a consistent backup.
3. Create an EBS snapshot.
4. Verify snapshot completion.
5. Restore a volume from the snapshot.
6. Attach and mount the restored volume using a safe recovery procedure.
7. Verify the recovered data against the original records.

**Expected output:**

The snapshot is created successfully and the restored data matches the original stored data.

If the lab restricts the required operation, use an applicable approved alternative and document the restriction and recovery evidence.

**Planned evidence:** Snapshot status, restored volume configuration, recovery procedure, and recovered records, or approved alternative evidence.

### T6 — Security

**Goal:** Verify network access boundaries and IAM permissions.

**Prerequisites:**

- Configured VPC and security groups.
- Running EC2 application.
- Configured Docker networking.
- Available IAM permissions and private S3 storage.

**Test inputs:**

- Authorized application client.
- Unauthorized external database connection attempt.
- Unauthorized SSH connection attempt.
- Authorized and unauthorized storage access attempts.

**Test steps:**

1. Verify successful access to the permitted application endpoint.
2. Attempt external access to PostgreSQL port 5432.
3. Attempt SSH access from a source outside the permitted administrator address.
4. Verify the security group and database port configuration.
5. Verify the configured workload identity and permissions.
6. Perform an authorized storage operation.
7. Attempt a prohibited operation where permitted by the lab.
8. Record any IAM restrictions and applicable approved alternatives.

**Expected output:**

At least one permitted network path succeeds and two prohibited network paths are blocked.

Authorized operations succeed and unauthorized operations are denied where IAM testing is permitted.

**Planned evidence:** Security group configuration, network test results, IAM permissions, and allowed or denied operation outputs.

### T7 — Automation

**Goal:** Verify AWS CLI operations and reusable automation scripts.

**Prerequisites:**

- Configured AWS CLI access.
- Available AWS lab session.
- Documented reusable scripts.

**Test inputs:** Approved resource identifiers and script configuration parameters.

**Test steps:**

1. Execute at least three AWS CLI operations covering at least two AWS services.
2. Verify the returned outputs.
3. Review the reusable script configuration.
4. Execute the script using approved resources.
5. Verify its results.
6. Document its reproducibility, advantages, and limitations compared with manual console operations.

**Expected output:**

The AWS CLI operations and reusable script execute successfully or produce verifiable results consistent with the intended infrastructure configuration.

**Planned evidence:** CLI commands, sanitized outputs, script files, and execution results.

### T8 — Operational Failure

**Goal:** Verify diagnosis and recovery of a stopped or unhealthy container.

**Prerequisites:**

- Running Docker Compose deployment.
- Available application and database logs.
- Existing synthetic report data.

**Test inputs:** Controlled database container failure.

**Test steps:**

1. Verify normal application operation.
2. Stop the database service.
3. Attempt to retrieve an existing report.
4. Inspect Compose service status and application logs.
5. Identify the cause of the failure.
6. Restart the affected service.
7. Verify service readiness and health.
8. Repeat the search request.
9. Verify that existing report data remains available.

**Expected output:**

The failure is identified using service status and logs, the affected service is recovered, and the application resumes normal operation without losing existing report data.

**Planned evidence:** Failure symptoms, service status, error logs, recovery commands, and successful post-recovery retrieval.

#### Actual Execution Note — 2026-12-18

The operational failure test was performed by deliberately stopping the application container instead of the database container.

The application endpoint became unavailable while PostgreSQL remained healthy and continued accepting connections.

Docker Compose service status and application logs were inspected to identify the stopped service. The application container was then manually restarted.

Successful HTTP responses and preservation of the existing database records were verified after recovery.

The measured elapsed time from the controlled stop to successful recovery verification was 71 seconds, including manual diagnosis and verification.

This test demonstrates controlled service failure diagnosis and manual recovery. It does not represent an unexpected database crash or automatic container recovery test.

**Final result: PASS.**

## 6. Test Execution Record

The mandatory project tests were executed during Milestone C using the final AWS deployment and supporting local verification environments.

The following table records the final execution results as of 2026-12-19.

| Test ID | Execution Date | Actual Result | Pass / Fail | Evidence Reference |
|---|---|---|---|---|
| T1 | 2026-12-18 | Deployed application returned HTTP 200 and supported the report and search workflow. | PASS | [Network Security Results](network-security-results.md) |
| T2 | 2026-12-18 | Application and PostgreSQL containers were healthy and communicated through the Docker Compose network. | PASS | [AWS Deployment](../docs/operations/aws-deployment.md) |
| T3 | 2026-12-18 | Database records survived container recreation and EC2 stop/start using EBS-backed storage. | PASS | [Persistence and Recovery Results](persistence-recovery-results.md) |
| T4 | 2026-12-18 | S3 versioning, previous-version retrieval, and blocked anonymous object access were verified. | PASS | [Storage Security Results](storage-security-results.md) |
| T5 | 2026-12-18 | An EBS snapshot was restored to a separate recovery volume and existing data was retrieved successfully. | PASS | [Persistence and Recovery Results](persistence-recovery-results.md) |
| T6 | 2026-12-18 to 2026-12-19 | Authorized access, blocked PostgreSQL access, unauthorized SSH restrictions, and IAM allowed and denied operations were verified. | PASS | [Network Security Results](network-security-results.md), [IAM Permission Matrix](../docs/aws/iam-permission-matrix.md) |
| T7 | 2026-12-18 | The reusable AWS CLI inspection script executed successfully and was reproduced from a separate workspace. | PASS | [Inspection Script](../scripts/inspect-infrastructure.sh) |
| T8 | 2026-12-18 | Controlled application container failure was diagnosed and recovered without losing existing database records. | PASS | [Final Testing Results](final-test-results.md) |

### Final Execution Summary

| Metric | Result |
|---|---|
| Mandatory tests | 8 |
| Passed | 8 |
| Failed | 0 |
| Conditional | 0 |
| Pending | 0 |
| Pass rate | 100% |

The initial conditional unauthorized SSH result was resolved through follow-up verification on 2026-12-19 using two different Internet networks.

Documented AWS Academy Learner Lab restrictions and IAM policy inspection limitations remain applicable.

Additional application integration testing verified S3 image cleanup following a simulated database insertion failure on 2026-12-19.

## 7. Existing Supporting Test Results

Previously documented testing results are available in:

- [Application Local Testing Results](application-testing-results.md)
- [Network Security Results](network-security-results.md)
- [Application Testing Evidence](../evidence/milestone-b/application-testing/)
- [Search Testing Evidence](../evidence/milestone-b/search-testing/)
- [Networking Evidence](../evidence/milestone-b/networking/)
- [Persistence and Recovery Results](persistence-recovery-results.md)
- [Storage Security Results](storage-security-results.md)
- [AWS Deployment](../docs/operations/aws-deployment.md)
- [Final Testing Results](final-test-results.md)
- [Final NET-03 Evidence](../evidence/milestone-c/network-security/net-03/)

Existing results must be reviewed against the mandatory test criteria before being used to establish a pass or fail outcome.

Local application testing does not independently establish successful AWS deployment, Docker Compose integration, Amazon EBS persistence, or Amazon S3 integration.

## 8. Testing Restrictions

- Use synthetic data only.
- Do not expose credentials or sensitive information.
- Do not create chargeable infrastructure without approval.
- Do not delete persistent data during container recreation tests.
- Document AWS Academy Learner Lab restrictions.
- Use only applicable pre-approved alternatives or alternatives approved by the teaching team.
- Record actual results honestly.
- Do not mark an unexecuted test as passed.

## 9. References

- CSE363 Cloud Computing Project requirements, Section 8 — Minimum verification and demonstration standard.
- CSE363 Cloud Computing Project requirements, R1–R8.
- GitHub Issue #8.
- [Application Design](../docs/architecture/application-design.md).
