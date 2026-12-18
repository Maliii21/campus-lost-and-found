# IAM Configuration

## 1. Overview

The Campus Lost-and-Found application uses the AWS Academy
Learner Lab pre-provisioned IAM identity.

- Instance profile: LabInstanceProfile
- IAM role: LabRole
- AWS region: us-east-1
- Verification date: 2026-12-18
- Related issues: #5 and #11

## 2. Workload Authentication

The EC2 instance uses an attached IAM instance profile.
Temporary AWS credentials are provided through the instance
metadata service with IMDSv2 enabled.

Boto3 uses its default credential provider chain.
No access key or secret access key is passed to the S3 client.

## 3. Role Inspection

The role trust configuration permits EC2 to assume the role.

The following attached policies were observed:

- AmazonSSMManagedInstanceCore
- AmazonEKSClusterPolicy
- AmazonEC2ContainerRegistryReadOnly
- AmazonEKSWorkerNodePolicy
- VocLabPolicy1
- VocLabPolicy2
- VocLabPolicy3

No inline role policies were returned.

Detailed managed policy inspection using iam:GetPolicy
was explicitly denied by VocLabPolicy2.

No IAM policy changes were performed.

## 4. Verification

The following command verified the EC2 workload identity:

    aws sts get-caller-identity

The returned identity was an assumed-role session using LabRole.

Boto3 authentication was also verified from inside the Flask
application container.

Actual result:

    Credential source: iam-role
    IAM identity: assumed-role/LabRole

The application successfully uploaded an image to S3 and
displayed it through a temporary presigned URL.

Anonymous S3 object retrieval returned AccessDenied.

## 5. Roles versus Embedded Credentials

IAM roles provide temporary credentials that can be refreshed
automatically and avoid storing permanent access keys in source
code, Docker images or environment configuration files.

The Learner Lab role is used as provided. Its permissions are
broader than the minimum required application permissions.

## 6. Limitations

- Detailed managed policy inspection was restricted.
- Strict least privilege could not be independently established.
- Custom IAM policies were not created.
- The application has no separate end-user IAM identities.
- Presigned URLs provide temporary bearer access to images.

## 7. Evidence

- evidence/milestone-c/storage/01-iam-workload-identity.png
- evidence/milestone-c/storage/02-iam-policy-inspection-denied.png
- evidence/milestone-c/storage/03-iam-storage-read-permissions.png
- evidence/milestone-c/storage/25-s3-anonymous-access-denied.png
- evidence/milestone-c/storage/26-s3-boto3-workload-identity.png

See iam-permission-matrix.md for detailed permission results.
