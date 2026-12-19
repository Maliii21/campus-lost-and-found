# S3 Storage Plan

## 1. Purpose

Related issues: #5 and #11.

Amazon S3 provides object storage for images uploaded
through the Campus Lost-and-Found application.

PostgreSQL stores report metadata and image object keys,
while S3 stores the actual image files.

## 2. Storage Design

| Parameter | Selected Configuration |
|---|---|
| Region | us-east-1 |
| Bucket access | Private |
| Object prefix | reports/ |
| Versioning | Enabled |
| Block Public Access | Enabled |
| Encryption | SSE-S3 (AES256) |
| Authentication | EC2 IAM role |
| Image retrieval | Presigned URLs |
| URL expiration | 300 seconds |
| Maximum image size | 5 MiB |
| Allowed extensions | jpg, jpeg, png, webp |

## 3. Application Integration Interface

The Flask storage module provides three functions:

- upload_image(image): uploads an image and returns its object key.
- delete_image(image_key): attempts image cleanup after a failed
  database insertion.
- get_image_url(image_key): generates a temporary presigned URL.

Each uploaded image receives a unique UUID-based filename.

The application stores the object key in PostgreSQL rather
than storing image content or temporary URLs in the database.

## 4. Access and Security

The application uses Boto3 with the EC2 instance profile.

No permanent AWS credentials are embedded in the application.

Anonymous direct object access is blocked.

Presigned URLs provide temporary bearer access to images
displayed in search results.

## 5. Storage Separation

EBS provides persistent block storage for PostgreSQL.

S3 provides object storage for uploaded images.

Local development retains local image storage when
S3_BUCKET_NAME is not configured.

## 6. Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Public image exposure | Block Public Access |
| Embedded AWS credentials | EC2 IAM role |
| Object name collisions | UUID-based object keys |
| Accidental object overwrite | S3 Versioning |
| Long-lived image access | 300-second presigned URLs |
| Failed database insertion | Attempt object version cleanup |
| Increasing storage costs | Review unused objects and versions |

## 7. Implementation Status

Implemented on 2026-12-18.

Image upload, authorized retrieval, version recovery,
anonymous access denial and PostgreSQL integration were verified.

The database failure cleanup path was verified on AWS on 2026-12-19 using controlled fault injection. The temporary object version was deleted successfully, with no remaining versions or delete markers.

See s3-configuration.md for implementation details.
