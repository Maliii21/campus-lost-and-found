# Final Test Results

## 1. Project Information

| Item | Details |
|---|---|
| Project | Campus Lost-and-Found |
| Course | CSE363 — Cloud Computing |
| Milestone | C — Final Submission |
| Related issue | #14 |
| Testing dates | 2026-12-18 to 2026-12-19 |
| Final assessment | 8/8 mandatory tests passed |

## 2. Testing Objective

The objective of final testing is to verify that the deployed application satisfies the mandatory project test criteria and demonstrates functional application workflows, container cooperation, persistent storage, data protection, recovery, network security, infrastructure automation, and operational failure handling.

The final assessment consolidates previously documented test results and additional integration verification.

## 3. Testing Environment

| Component | Configuration |
|---|---|
| Cloud provider | AWS Academy Learner Lab |
| AWS Region | us-east-1 |
| Availability Zone | us-east-1a |
| Compute | Amazon EC2 t3.small |
| Operating system | Amazon Linux 2023 |
| Application | Flask with Gunicorn |
| Database | PostgreSQL 16 |
| Container orchestration | Docker Compose |
| Persistent storage | Encrypted 10 GiB gp3 EBS volume |
| Object storage | Private, version-enabled Amazon S3 bucket |
| IAM | Learner Lab instance profile and temporary credentials |
| Network | Custom VPC with public and private subnets |
| Access control | Restricted IPv4 security group rules |

Synthetic report records and test images were used during verification.

## 4. Mandatory Test Results

### T1 — Reachability

**Objective:** Verify that the deployed application is accessible from an authorized client.

**Actual results:**

- The application returned HTTP 200.
- The initial measured response time was 0.355031 seconds.
- The application remained accessible after EC2 restart.
- Lost and Found report submission and search workflows were verified during final deployment testing.

**Result: PASS**

Evidence:

- [Network Security Results](network-security-results.md)
- [AWS Deployment](../docs/operations/aws-deployment.md)

### T2 — Container Cooperation

**Objective:** Verify successful communication between the application and database containers.

**Actual results:**

- Both application and PostgreSQL containers reached healthy status.
- PostgreSQL accepted connections.
- Flask communicated with PostgreSQL through the Docker Compose network.
- Report insertion and retrieval succeeded.
- PostgreSQL was not published on the EC2 host.

**Result: PASS**

Evidence:

- [AWS Deployment](../docs/operations/aws-deployment.md)
- [Docker Deployment Evidence](../evidence/milestone-c/docker-deployment/)

### T3 — Persistence

**Objective:** Verify that database records survive container recreation and EC2 restart.

**Actual results:**

- PostgreSQL data was stored on an encrypted EBS volume.
- Existing records survived database container recreation.
- Existing records survived EC2 stop/start.
- EBS mounted automatically after restart.
- Docker and the deployed services restarted successfully.

**Result: PASS**

Evidence:

- [Persistence and Recovery Results](persistence-recovery-results.md)
- [EBS Configuration](../docs/aws/ebs-configuration.md)
- [EC2 Restart Verification](../docs/operations/ec2-restart.md)

### T4 — Storage Protection

**Objective:** Verify S3 data protection and object versioning.

**Actual results:**

- S3 Block Public Access was enabled.
- Bucket versioning was enabled.
- Default server-side encryption using SSE-S3 was verified.
- Two versions of a synthetic test object were created.
- The previous object version was retrieved successfully.
- Anonymous object access was denied.
- Application image upload and presigned image retrieval were separately verified.

**Result: PASS**

Evidence:

- [Storage Security Results](storage-security-results.md)
- [S3 Configuration](../docs/aws/s3-configuration.md)
- [Storage Evidence](../evidence/milestone-c/storage/)

### T5 — Recovery

**Objective:** Demonstrate recovery of persistent database data from an EBS snapshot.

**Actual results:**

- PostgreSQL was stopped gracefully before snapshot creation.
- An encrypted EBS snapshot was created successfully.
- A separate recovery volume was created from the completed snapshot.
- The recovered database was accessed using an isolated PostgreSQL container.
- The existing test record was retrieved successfully.
- Temporary recovery resources were removed after verification.
- The original database remained available after recovery testing.

**Result: PASS**

Evidence:

- [Persistence and Recovery Results](persistence-recovery-results.md)
- [Backup and Restore Procedure](../docs/operations/backup-restore.md)

### T6 — Security

**Objective:** Verify network access restrictions and IAM access controls.

**Actual results:**

- Application access from the authorized network succeeded.
- External PostgreSQL access was blocked.
- No inbound security group rule permitted TCP port 5432.
- PostgreSQL had no published host port.
- Authorized SSH connectivity succeeded.
- Unauthorized SSH connectivity was blocked during follow-up verification.
- IAM workload credentials and selected allowed and denied operations were verified.

The initial unauthorized SSH test performed through AWS CloudShell on 2026-12-18 was conditional because routing limitations could not be excluded.

On 2026-12-19, follow-up verification was performed using the same Windows workstation connected to two different Internet networks.

| Verification | Expected | Actual |
|---|---|---|
| Authorized EC2 TCP 22 access before testing | Successful | Successful |
| Alternative network public IP | Outside authorized CIDR | Confirmed |
| Alternative network Internet connectivity | Successful | Successful |
| Alternative network outbound TCP 22 access to GitHub | Successful | Successful |
| Unauthorized EC2 TCP 22 access | Blocked | Blocked |
| Authorized EC2 TCP 22 access after testing | Successful | Successful |

No security group rules were modified during the follow-up test.

The outstanding unauthorized SSH verification was resolved. Full IAM policy inspection remained restricted by the Learner Lab environment.

**Result: PASS**

Evidence:

- [Network Security Results](network-security-results.md)
- [Security Groups](../docs/aws/security-groups.md)
- [IAM Permission Matrix](../docs/aws/iam-permission-matrix.md)
- [Authorized SSH Before](../evidence/milestone-c/network-security/net-03/01-authorized-ssh-before.png)
- [Unauthorized SSH Test](../evidence/milestone-c/network-security/net-03/02-unauthorized-ssh-test.png)
- [Authorized SSH After](../evidence/milestone-c/network-security/net-03/03-authorized-ssh-after.png)

### T7 — Automation

**Objective:** Verify reproducible AWS CLI operations using a reusable automation script.

**Actual results:**

- The infrastructure inspection script executed successfully.
- EC2, VPC, subnet, security group, EBS, snapshot and S3 information was retrieved.
- Missing arguments and invalid instance identifier input were handled.
- Successful execution returned exit code 0.
- A teammate reproduced successful execution from a separate project workspace using the same workstation and authorized AWS environment.

**Result: PASS**

Evidence:

- [Infrastructure Inspection Script](../scripts/inspect-infrastructure.sh)
- [AWS CLI Operations](../docs/operations/aws-cli-operations.md)
- [Operations Evidence](../evidence/milestone-c/operations/)

### T8 — Operational Failure

**Objective:** Demonstrate service failure diagnosis and recovery.

**Actual results:**

- The application container was deliberately stopped.
- The application endpoint became unavailable.
- PostgreSQL remained healthy and continued accepting connections.
- Docker Compose service status and application logs were inspected.
- The application container was manually restarted.
- Successful HTTP responses were restored.
- Existing database records were preserved.
- Both containers subsequently returned to healthy status.

The measured elapsed time from the controlled stop to successful recovery verification was 71 seconds, including manual diagnosis and verification.

This measurement does not represent exact application downtime or automatic restart duration.

**Result: PASS**

Evidence:

- [Failure Recovery](../docs/operations/failure-recovery.md)
- [Operations Evidence](../evidence/milestone-c/operations/)

## 5. Additional Application Integration Testing

### APP-06 — S3 Cleanup Following Database Insertion Failure

**Execution date:** 2026-12-19

**Objective:** Verify that an uploaded S3 image is removed when subsequent database insertion fails.

A controlled database insertion failure was simulated using the Flask test client. The actual S3 upload and cleanup operations were executed against the deployed AWS storage environment.

| Verification | Actual result | Status |
|---|---|---|
| Temporary image upload | Successful | PASS |
| Simulated database insertion failure | Triggered | PASS |
| Application error response | HTTP 500 | PASS |
| Image cleanup invocation | One call | PASS |
| Remaining versions and delete markers for the temporary key | Zero | PASS |
| Existing database records | All four retained | PASS |
| Application and database health after testing | Healthy | PASS |
| Home and search endpoints | HTTP 200 | PASS |

The controlled failure did not require stopping PostgreSQL or modifying existing application records.

**Result: PASS**

Evidence:

- [Storage Security Results](storage-security-results.md)
- [S3 Cleanup Failure Test](../evidence/milestone-c/final-testing/01-s3-cleanup-failure-test.png)
- [Post-Cleanup Verification](../evidence/milestone-c/final-testing/02-post-cleanup-verification.png)

## 6. Monitoring and Operational Verification

Operational monitoring included:

- EC2 instance and status checks.
- CloudWatch CPU utilization.
- CloudWatch network input and output.
- Operating system memory and filesystem usage.
- Docker container resource usage.
- Application HTTP health verification.
- PostgreSQL readiness verification.

The monitoring results demonstrated successful operation during the observed testing period. They do not represent a formal load or scalability benchmark.

Evidence:

- [Monitoring Documentation](../docs/operations/monitoring.md)
- [Operations Evidence](../evidence/milestone-c/operations/)

## 7. Final Test Summary

| Test ID | Test | Final Status |
|---|---|---|
| T1 | Reachability | PASS |
| T2 | Container Cooperation | PASS |
| T3 | Persistence | PASS |
| T4 | Storage Protection | PASS |
| T5 | Recovery | PASS |
| T6 | Security | PASS |
| T7 | Automation | PASS |
| T8 | Operational Failure | PASS |

## 8. Test Statistics

| Metric | Result |
|---|---|
| Total mandatory tests | 8 |
| Passed | 8 |
| Failed | 0 |
| Conditional | 0 |
| Pending | 0 |
| Mandatory test pass rate | 100% |
| Additional APP-06 test | PASS |

The additional APP-06 test is not included in the mandatory test pass-rate calculation.

## 9. Testing Limitations

- Full IAM policy inspection was restricted by the AWS Academy Learner Lab environment. Strict least-privilege compliance was not independently established.
- The final unauthorized SSH test used two different Internet networks on the same physical workstation.
- TCP connectivity results provide practical verification of access restrictions but do not independently identify every network component responsible for packet filtering.
- Automation and deployment reproduction used separate project workspaces on the same physical workstation.
- Automation input validation was verified, but an actual AWS service failure was not deliberately induced.
- Operational failure testing involved a controlled application container stop and manual recovery rather than an unexpected database crash.
- The APP-06 test simulated database insertion failure rather than an actual PostgreSQL outage.
- Image validation checks were limited to the implemented file extension and size restrictions.
- Presigned URL expiration was configured but was not separately tested by waiting for expiration.
- The deployment uses a single EC2 instance and does not demonstrate multi-instance high availability.
- Final resource teardown is deferred until completion of the demonstration and submission activities.

## 10. Requirements Traceability

The final results are mapped to the project requirements and supporting implementation evidence.

References:

- [Requirements Traceability Matrix](../docs/requirements-traceability.md)
- [Mandatory Test Plan](test-plan.md)
- [Application Testing Results](application-testing-results.md)
- [Architecture Rationale](../docs/architecture/architecture-rationale.md)

## 11. Conclusion

The Campus Lost-and-Found application successfully completed all eight mandatory project tests.

Final verification demonstrated application reachability, container cooperation, persistent database storage, S3 data protection, snapshot-based recovery, network and IAM access controls, reproducible infrastructure automation, and controlled operational failure recovery.

The previously conditional unauthorized SSH result was resolved through follow-up verification on 2026-12-19.

Additional application integration testing confirmed successful S3 image cleanup following a simulated database insertion failure without losing existing report records.

The final mandatory test pass rate is 100% (8/8), with documented environmental and testing limitations retained for transparency.