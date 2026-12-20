# S3 Configuration

## 1. Deployment Information

- Project: Campus Lost-and-Found
- Related issue: #11
- Implementation date: 2026-12-18
- Region: us-east-1
- Bucket naming convention: campus-lost-and-found-<account-id>
- Object prefix: reports/

The actual bucket name is configured in the server .env file.

## 2. Bucket Configuration

The bucket was created using the AWS CLI from the EC2 instance.

    aws s3api create-bucket --bucket "$BUCKET_NAME" --region us-east-1

All four Block Public Access settings were enabled:

- BlockPublicAcls: true
- IgnorePublicAcls: true
- BlockPublicPolicy: true
- RestrictPublicBuckets: true

Versioning was enabled using:

    aws s3api put-bucket-versioning --bucket "$BUCKET_NAME" --versioning-configuration Status=Enabled

Default server-side encryption was verified as SSE-S3
using AES256.

## 3. Configuration Verification

    aws s3api get-public-access-block --bucket "$BUCKET_NAME"
    aws s3api get-bucket-versioning --bucket "$BUCKET_NAME"
    aws s3api get-bucket-encryption --bucket "$BUCKET_NAME"

All required bucket settings were verified successfully.

## 4. Application Configuration

The application uses Boto3 version 1.40.0.

Required environment variables:

    AWS_DEFAULT_REGION=us-east-1
    S3_BUCKET_NAME=<project-bucket-name>
    S3_OBJECT_PREFIX=reports/
    S3_PRESIGNED_URL_EXPIRATION=300

Docker Compose passes these settings to the Flask container.

The actual .env file must not be committed to Git.

## 5. Image Upload Workflow

1. The user submits a report with an optional image.
2. Flask validates the image extension and file size.
3. The storage module generates a unique object key.
4. Boto3 uploads the image to the private S3 bucket.
5. PostgreSQL stores the report and its image object key.
6. The search route retrieves the report metadata.
7. Boto3 generates a temporary presigned URL.
8. The browser retrieves and displays the image.

No database schema changes were required.

## 6. IAM Authentication

Boto3 authentication was verified inside the running
application container.

Actual credential source:

    iam-role

The STS identity confirmed the use of LabRole.

No permanent AWS access keys were configured in the application.

## 7. Versioning and Security Verification

A synthetic text object was uploaded twice using the key:

    tests/versioning-test.txt

Two distinct object versions were returned.

The previous version was retrieved successfully with
the original content:

    Campus Lost and Found - Version 1

An unsigned GetObject request returned AccessDenied.

## 8. Application Integration Verification

A synthetic report was submitted through the deployed website.

| Field | Actual Result |
|---|---|
| Report ID | 2 |
| Item name | S3 Test Backpack |
| Report type | Lost |
| Category | Bags |
| Location | Engineering Building |
| Image size | 21517 bytes |
| Image display | Successful |
| PostgreSQL object key | Matching S3 object |
| Application container | Healthy |
| PostgreSQL container | Healthy |

Verified object key:

    reports/c347e728a3864f8cbd0ee5740c0ee361.jpg

The image was successfully displayed in the search results.

## 9. Limitations

- S3 image cleanup was verified on 2026-12-19 using a simulated
  database insertion failure. A real PostgreSQL outage was not tested.
- Image validation checks extension and size, not decoded
  image content.
- Presigned URLs are temporary bearer URLs, not per-user
  authorization controls.
- Local image upload remains supported, but local image
  display is not implemented by the S3 retrieval function.
- Strict least-privilege IAM permissions were not established
  because the pre-provisioned Learner Lab role is used.

## 10. Cost and Cleanup

S3 charges may include object storage, requests, data transfer
and retained object versions.

The synthetic versioning object and application test image
are retained temporarily for demonstration and evidence.

Unused object versions should be removed during approved
final cleanup.

## 11. Evidence

- 23-s3-bucket-configuration.png
- 24-s3-versioning-and-retrieval.png
- 25-s3-anonymous-access-denied.png
- 26-s3-boto3-workload-identity.png
- 27-s3-application-image-display.png
- 28-s3-postgresql-object-key-verification.png

Evidence directory:

    evidence/milestone-c/storage/

Detailed security results are documented in
../../tests/storage-security-results.md.
