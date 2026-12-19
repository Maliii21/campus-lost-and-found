# Defect Log

Project: Campus Lost-and-Found
Milestone: C — Final Submission
Related issue: #14
Last updated: 2026-12-19

## 1. Purpose

This document records defects, deployment issues, verification gaps, corrective actions, and remaining limitations identified during project development and final AWS integration.

Only observed issues and documented verification gaps are included. Environmental restrictions are distinguished from application defects.

## 2. Severity Classification

| Severity | Description |
|---|---|
| High | Prevents deployment, affects essential functionality, or creates a significant data protection risk. |
| Medium | Affects functionality, reliability, reproducibility, or verification but has an available corrective action. |
| Low | Affects documentation, maintainability, or non-critical behavior. |

## 3. Defect and Issue Register

| ID | Category | Description | Severity | Corrective Action | Status |
|---|---|---|---|---|---|
| DEF-01 | Deployment | Windows CRLF line endings prevented AWS infrastructure Bash scripts from executing correctly. | Medium | Converted affected scripts to Unix LF line endings and verified Bash syntax before execution. | Resolved |
| DEF-02 | Connectivity | EC2 public IPv4 address changed after instance stop/start, invalidating the previous connection endpoint. | Medium | Retrieved the current public IPv4 address and reverified authorized connectivity. | Resolved |
| DEF-03 | Access configuration | The authorized client public IPv4 address changed, requiring an update to the restricted security group rules. | Medium | Updated the authorized IPv4 /32 rules without permitting unrestricted inbound access. | Resolved |
| DEF-04 | Deployment | Docker Compose commands executed from a different deployment directory used an unintended project context. | Medium | Used an explicit Compose project name and documented the correct deployment commands. | Resolved |
| DEF-05 | Storage reliability | A missing EBS mount could allow incorrect persistent storage initialization. | High | Configured an explicit EBS bind mount, disabled automatic host path creation, and added a Docker systemd mount dependency. | Mitigated |
| DEF-06 | Data consistency | A successful S3 image upload followed by database insertion failure could leave an orphaned object version. | High | Implemented cleanup of the uploaded object version and verified the failure-handling path through APP-06. | Resolved |
| DEF-07 | Security verification | The initial unauthorized SSH test was inconclusive because CloudShell routing limitations could not be excluded. | Medium | Repeated verification using two different Internet networks, including authorized before-and-after checks and an outbound SSH positive control. | Resolved |
| DEF-08 | Documentation | Final test records and requirements traceability initially contained pending or conditional results. | Low | Updated the test plan, traceability matrix, security documentation, and consolidated final test results. | Resolved |

## 4. Corrective Action Verification

### DEF-01 — Bash Script Compatibility

The affected infrastructure scripts were normalized to LF line endings. Bash syntax validation and subsequent infrastructure execution succeeded.

The final infrastructure verification reported 10/10 successful checks.

Evidence: [Network Security Results](network-security-results.md).

### DEF-02 and DEF-03 — Connectivity Configuration

The current EC2 endpoint and authorized client IPv4 address were identified.

Application and SSH connectivity were successfully reverified while retaining restricted inbound access.

Evidence:

- [EC2 Restart Verification](../docs/operations/ec2-restart.md)
- [Security Groups](../docs/aws/security-groups.md)
- [Network Security Results](network-security-results.md)

### DEF-04 — Docker Compose Project Context

An explicit Compose project name was used to ensure that deployment commands targeted the intended application and database services.

Both containers subsequently reached healthy status, and existing database records were preserved.

Evidence: [AWS Deployment](../docs/operations/aws-deployment.md).

### DEF-05 — EBS Mount Protection

Persistent PostgreSQL storage was configured using an explicit EBS-backed bind mount.

Automatic creation of the host storage path was disabled, and Docker startup was configured to depend on the EBS mount.

Successful automatic mounting, container startup, and database persistence were verified after EC2 restart.

The missing-mount failure scenario was not deliberately induced. Therefore, this risk is classified as mitigated rather than fully verified under failure conditions.

Evidence: [Persistence and Recovery Results](persistence-recovery-results.md).

### DEF-06 — S3 Orphaned Object Cleanup

A controlled database insertion failure was simulated on 2026-12-19.

The verification confirmed:

- Successful temporary image upload.
- HTTP 500 response following the simulated insertion failure.
- Successful cleanup invocation.
- Zero remaining object versions or delete markers for the temporary image key.
- Preservation of all four existing database records.
- Healthy application and database containers after testing.

Final verification: PASS.

Evidence:

- [Storage Security Results](storage-security-results.md)
- [S3 Cleanup Test](../evidence/milestone-c/final-testing/01-s3-cleanup-failure-test.png)
- [Post-Cleanup Verification](../evidence/milestone-c/final-testing/02-post-cleanup-verification.png)

### DEF-07 — Unauthorized SSH Verification

The initial conditional result was resolved on 2026-12-19.

The alternative Internet network successfully connected to GitHub on TCP port 22 but could not connect to the EC2 instance on the same port.

Authorized EC2 TCP port 22 connectivity succeeded before and after the unauthorized connection attempt.

No security group rules were modified during the follow-up test.

Final NET-03 verification: PASS.

Evidence:

- [Network Security Results](network-security-results.md)
- [NET-03 Evidence](../evidence/milestone-c/network-security/net-03/)

### DEF-08 — Final Documentation Consistency

The final mandatory test execution record and requirements traceability were updated to reflect the completed verification.

All eight mandatory tests were recorded as PASS, with environmental and testing limitations retained.

Evidence:

- [Final Test Results](final-test-results.md)
- [Test Plan](test-plan.md)
- [Requirements Traceability](../docs/requirements-traceability.md)

## 5. Remaining Limitations

The following limitations are retained separately from resolved defects.

| ID | Limitation | Current Treatment |
|---|---|---|
| LIM-01 | Full IAM policy inspection is restricted by the AWS Academy Learner Lab environment. | Selected allowed and denied operations were verified. Strict least-privilege compliance was not independently established. |
| LIM-02 | The deployment uses a single EC2 instance. | Multi-instance high availability is outside the implemented architecture. |
| LIM-03 | Image validation is limited to file extension and size checks. | Full image-content validation was not implemented. |
| LIM-04 | Presigned URL expiration was configured but not separately tested by waiting for expiration. | Configuration and successful image retrieval were verified. |
| LIM-05 | Automation and deployment reproduction used separate workspaces on the same physical workstation. | Cross-machine reproduction was not established. |
| LIM-06 | Operational failure testing used a controlled application container stop. | Manual recovery was verified; unexpected database crashes and automatic recovery were not tested. |
| LIM-07 | S3 cleanup testing simulated database insertion failure. | Actual S3 operations were verified without deliberately interrupting PostgreSQL. |
| LIM-08 | Final resource teardown has not yet been performed. | Cleanup is deferred until demonstration and submission activities are complete. |

## 6. Defect Summary

| Metric | Count |
|---|---|
| Recorded defects, issues, and verification gaps | 8 |
| Resolved | 7 |
| Mitigated with remaining verification limitation | 1 |
| Unresolved defects blocking the tested mandatory workflows | 0 |
| Separately documented limitations | 8 |

## 7. Final Assessment

The recorded deployment issues and outstanding verification gaps were addressed through corrective actions and follow-up testing.

The EBS mount protection risk was mitigated, although its negative failure scenario was not deliberately tested.

All eight mandatory project tests and the additional APP-06 integration test achieved PASS.

No unresolved defect was identified that prevented the tested mandatory workflows from completing successfully.

Remaining environmental, architectural, and testing limitations are documented for transparency and future improvement.

Reference: [Final Test Results](final-test-results.md).