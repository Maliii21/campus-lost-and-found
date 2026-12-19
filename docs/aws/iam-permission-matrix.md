# IAM Permission Matrix

## Project Information

- Project: Campus Lost-and-Found
- Course: CSE363 - Cloud Computing
- Related Issues: #5 and #11
- Verification Date: 2026-12-18
- Environment: AWS Academy Learner Lab
- Region: us-east-1

## 1. Identity and Access Requirements

| Identity | Required Access | Purpose |
|---|---|---|
| Authorized team administrator | EC2, VPC, EBS and S3 management | Infrastructure provisioning and maintenance |
| EC2 workload role | S3 object upload and retrieval | Application image storage |
| EC2 workload role | S3 object deletion | Cleanup after failed report creation |
| Storage administrator | EBS snapshot and volume management | Backup and recovery |
| Application user | Flask reporting and search interfaces | Submit and retrieve reports |
| Anonymous S3 requester | No direct object access | Prevent unauthorized storage access |

## 2. Permission Verification

| AWS Action | Expected | Actual |
|---|---|---|
| sts:GetCallerIdentity | Allowed | Allowed |
| iam:GetRole | Allowed for inspection | Allowed |
| iam:ListAttachedRolePolicies | Allowed for inspection | Allowed |
| iam:ListRolePolicies | Allowed for inspection | Allowed |
| iam:GetPolicy | Restricted by lab | Explicitly denied |
| ec2:DescribeVolumes | Allowed | Allowed |
| ec2:CreateVolume | Allowed | Allowed |
| ec2:AttachVolume | Allowed | Allowed |
| ec2:CreateSnapshot | Allowed | Allowed |
| ec2:DescribeSnapshots | Allowed | Allowed |
| ec2:DetachVolume | Allowed | Allowed |
| ec2:DeleteVolume | Allowed for temporary recovery storage | No error reported |
| s3:CreateBucket | Allowed | Allowed |
| s3:PutBucketPublicAccessBlock | Allowed | Allowed |
| s3:PutBucketVersioning | Allowed | Allowed |
| s3:PutObject | Allowed | Allowed |
| s3:ListBucket | Allowed | Allowed |
| s3:ListBucketVersions | Allowed | Allowed |
| s3:GetObjectVersion | Allowed | Allowed |
| s3:GetObject | Allowed for authorized identity | Allowed |
| s3:GetObject without authentication | Denied | AccessDenied |
| s3:DeleteObjectVersion | Required for failed upload cleanup | Allowed - verified on 2026-12-19 |

## 3. Least-Privilege Assessment

The application requires object-level permissions limited to
the project bucket and reports/ prefix.

The existing Learner Lab role provides broader infrastructure
permissions than the application requires.

Custom IAM policies were not created or modified because the
project uses the pre-provisioned Learner Lab identity.

The observed permissions do not demonstrate strict least privilege.
Policy inspection was restricted by an explicit lab policy denial.

## 4. Security Controls

- No permanent AWS access keys are embedded in application code.
- AWS credentials are obtained through the EC2 instance profile.
- S3 Block Public Access is enabled.
- Image retrieval uses presigned URLs with a 300-second lifetime.
- PostgreSQL is not published directly to the Internet.
- Sensitive environment configuration is excluded from Git.

## 5. Evidence

See evidence/milestone-c/storage/ for IAM identity,
permission restrictions, storage operations and security tests.
