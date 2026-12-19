# Requirements Traceability Matrix

**Project:** Campus Lost-and-Found

**Course:** CSE363 — Cloud Computing

**Milestone:** Milestone C — Final Submission

**Related Issue:** #9

**Author:** Maryam Elhabal

**Date:** 19 December 2026

## 1. Purpose

This matrix maps the compulsory technical requirements defined in Section 5 of the CSE363 Cloud Computing Project specification to the implemented components, supporting evidence, and relevant verification tests defined in Section 8.

## 2. Requirements Traceability Matrix

| ID | Requirement | Implementation and Verification | Evidence | Tests | Status |
|---|---|---|---|---|---|
| R1 | EC2: cloud compute and application delivery | Amazon Linux 2023 on t3.small in us-east-1a. Documented AMI, bootstrap, instance selection, restricted inbound access, and working deployed application. | [EC2 configuration](aws/ec2-configuration.md), [server bootstrap](aws/server-bootstrap.md), [AWS deployment](operations/aws-deployment.md), [Decision 01](research/decision-01.md) | T1, T2 | Implemented and verified |
| R2 | VPC and network isolation | Custom VPC, public and private subnets, route tables, Internet Gateway, and restricted security group. Application access, database isolation and unauthorized SSH access restrictions were verified. | [VPC configuration](aws/vpc-configuration.md), [security groups](aws/security-groups.md), [network tests](../tests/network-security-results.md) | T6 | Implemented — verified |
| R3 | IAM and access control | Existing LabInstanceProfile provides temporary role credentials. IAM permission matrix, allowed operations, and denied-action evidence documented. No embedded AWS access keys. | [IAM configuration](aws/iam-configuration.md), [IAM permission matrix](aws/iam-permission-matrix.md), [storage security tests](../tests/storage-security-results.md) | T6 | Verified using Learner Lab alternative |
| R4 | EBS: persistent block storage and recovery | Separate encrypted 10 GiB gp3 volume, ext4 filesystem, automatic mounting, and direct PostgreSQL bind mount. Persistence verified after container recreation and EC2 stop/start. Snapshot restored to a separate recovery volume. | [EBS configuration](aws/ebs-configuration.md), [backup and restore](operations/backup-restore.md), [persistence tests](../tests/persistence-recovery-results.md), [Decision 02](research/decision-02.md) | T3, T5 | Implemented and verified |
| R5 | S3: object storage, versioning and protected sharing | Private S3 image bucket with versioning, SSE-S3 encryption, Block Public Access, role-authorized uploads, and presigned image retrieval. Previous object version retrieved successfully. | [S3 configuration](aws/s3-configuration.md), [storage security tests](../tests/storage-security-results.md), [AWS deployment](operations/aws-deployment.md) | T1, T4 | Implemented and verified |
| R6 | Docker: complete multi-container solution | Custom Dockerfile, .dockerignore, two cooperating Compose services, environment configuration, health checks, restart policies, persistent storage, and clean AWS redeployment. Non-root execution and slim image optimization implemented. Measured image-size reduction: 87.7%. | [Dockerfile](../Dockerfile), [Compose](../compose.yaml), [AWS Compose](../compose.aws.yaml), [environment example](../.env.example), [experiment results](research/experiment-results.md), [AWS deployment](operations/aws-deployment.md) | T1, T2, T3, T8 | Implemented and verified |
| R7 | AWS CLI and repeatable operations | Meaningful CLI operations across EC2, EBS, and S3. Reusable infrastructure inspection and provisioning scripts with documented inputs and error handling. | [CLI operations](operations/aws-cli-operations.md), [CLI setup](operations/aws-cli-setup.md), [inspection script](../scripts/inspect-infrastructure.sh), [provisioning scripts](../scripts/aws/) | T7 | Implemented and verified |
| R8 | Operations, reliability and cost awareness | EC2 and CloudWatch metrics, Docker health and resource monitoring, controlled application interruption and recovery, estimated monthly cost of $6.32, hidden-charge analysis, and cleanup documentation. | [monitoring](operations/monitoring.md), [failure recovery](operations/failure-recovery.md), [cost analysis](cost/final-cost-analysis.md), [budget tracking](cost/budget-tracking.md), [cleanup checklist](operations/cleanup-checklist.md) | T5, T8 | Implemented — final teardown deferred |

## 3. Verification Summary

| Test ID | Required Verification | Result |
|---|---|---|
| T1 | Deployed application reachability and meaningful user workflow | PASS |
| T2 | Cooperation between two Compose services | PASS |
| T3 | Persistence after container recreation | PASS |
| T4 | S3 version history and controlled object access | PASS |
| T5 | EBS snapshot recovery | PASS |
| T6 | Network boundaries and IAM access control | PASS |
| T7 | AWS CLI and reusable script execution | PASS |
| T8 | Operational failure diagnosis and recovery | PASS |

Detailed test procedures and evidence are maintained in the corresponding test and operational documents.

## 4. Lab Restrictions and Remaining Limitations

| Area | Restriction or Limitation | Resolution or Remaining Action |
|---|---|---|
| R2 / T6 | Unauthorized-source SSH test requires independent network confirmation. | Existing security group configuration and connection results are documented. Final confirmation remains pending under Issue #10. |
| R3 / T6 | Custom IAM role and policy creation is restricted. Full managed-policy inspection is also restricted. | Use the pre-provisioned LabInstanceProfile as permitted by the project specification. Record actual allowed and denied operations. Strict least-privilege enforcement cannot be fully established. |
| R8 | Billing and Cost Explorer access is restricted. | Maintain documented cost estimates and Learner Lab budget tracking. Estimates are not actual billed charges. |
| R8 | Final resource teardown has not been performed. | Retain required resources for the approved demonstration and complete the cleanup checklist afterward. Full teardown verification remains pending. |
| R1 / R4 | Single-instance architecture. | Document the single point of failure and manual recovery approach. High availability is not implemented. |

## 5. Supporting Architecture and Research

- [Final architecture diagram](architecture/final-architecture.png)
- [Editable architecture diagram](architecture/final-architecture.drawio)
- [Architecture rationale](architecture/architecture-rationale.md)
- [Decision 01 — EC2 instance type](research/decision-01.md)
- [Decision 02 — PostgreSQL persistent storage](research/decision-02.md)
- [Decision 03 — Docker base image](research/decision-03.md)
- [Measured experiment results](research/experiment-results.md)

## 6. Conclusion

All eight compulsory technical requirements are mapped to the implemented architecture and available supporting evidence.

The matrix records the verified functionality and mandatory test results, while preserving documented Learner Lab restrictions and deferred operational activities. All eight mandatory tests achieved PASS following the final unauthorized SSH verification on 2026-12-19. IAM policy inspection limitations remain documented.
