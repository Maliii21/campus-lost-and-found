# Storage and Security Test Results

## 1. Test Information

- Project: Campus Lost-and-Found
- Related issues: #5 and #11
- Requirements: R3 and R5
- Mandatory tests: T4 and IAM portion of T6
- Execution date: 2026-12-18
- Environment: AWS Academy Learner Lab
- Region: us-east-1

All test inputs were synthetic.

## 2. IAM Verification

| ID | Objective | Procedure | Expected | Actual | Result |
|---|---|---|---|---|---|
| IAM-01 | Verify EC2 identity | Run STS GetCallerIdentity | LabRole session | LabRole session returned | PASS |
| IAM-02 | Verify role configuration | Inspect role and attached policies | Role information available | Role and policy names returned | PASS |
| IAM-03 | Verify lab restriction | Execute iam:GetPolicy | Access denied | Explicit denial by VocLabPolicy2 | PASS |
| IAM-04 | Verify storage permissions | Execute EBS and S3 operations | Authorized operations succeed | Required tested operations succeeded | PASS |
| IAM-05 | Verify container identity | Run Boto3 credential and STS checks | IAM role credentials | iam-role and LabRole | PASS |

## 3. S3 Configuration Tests

| ID | Objective | Procedure | Expected | Actual | Result |
|---|---|---|---|---|---|
| S3-01 | Create bucket | CreateBucket | Bucket created | Successful | PASS |
| S3-02 | Block public access | GetPublicAccessBlock | All four settings true | All four true | PASS |
| S3-03 | Enable versioning | GetBucketVersioning | Enabled | Enabled | PASS |
| S3-04 | Verify encryption | GetBucketEncryption | Server-side encryption | AES256 | PASS |

## 4. Versioning and Access Tests

Test object:

    tests/versioning-test.txt

Version 1 content:

    Campus Lost and Found - Version 1

Version 2 content:

    Campus Lost and Found - Version 2

| ID | Objective | Procedure | Expected | Actual | Result |
|---|---|---|---|---|---|
| S3-05 | Upload first version | PutObject | Version ID returned | Version ID returned | PASS |
| S3-06 | Upload second version | PutObject using same key | Different version ID | Distinct version ID | PASS |
| S3-07 | Verify version history | ListObjectVersions | Two versions | Two versions, latest identified | PASS |
| S3-08 | Retrieve previous version | GetObject with first version ID | Original Version 1 content | Exact Version 1 content | PASS |
| S3-09 | Deny anonymous access | GetObject with --no-sign-request | AccessDenied | AccessDenied | PASS |

## 5. Application Integration Tests

Input: S3 Test Backpack report with a synthetic JPG image.

| ID | Objective | Procedure | Expected | Actual | Result |
|---|---|---|---|---|---|
| APP-01 | Verify cloud deployment | Build and start Compose services | Both services healthy | Both healthy | PASS |
| APP-02 | Upload image | Submit report through browser | Successful report creation | Report ID 2 created | PASS |
| APP-03 | Verify metadata | Query PostgreSQL | Image object key stored | Object key present | PASS |
| APP-04 | Verify S3 object | List reports/ objects | Matching image object | Matching JPG, 21517 bytes | PASS |
| APP-05 | Verify image retrieval | Search for submitted report | Image displayed | Image displayed successfully | PASS |

Verified object key:

    reports/c347e728a3864f8cbd0ee5740c0ee361.jpg

## 6. Mandatory Test Assessment

- T4: PASS - S3 version history, previous version retrieval
  and controlled object access were demonstrated.
- T6 IAM component: PASS - authorized workload operations
  and a denied IAM policy inspection were demonstrated.
- T6 network component requires separate final verification.

## 7. Limitations

- Full IAM managed policy contents could not be inspected.
- Strict least privilege was not established.
- S3 cleanup was verified using a simulated database insertion failure; a real PostgreSQL outage and other failure scenarios were not tested.
- Presigned URL expiration was configured to 300 seconds;
  expiration behavior was not independently tested.
- Image content decoding was not tested.
- Local image display remains unsupported.

## 8. Evidence

Directory: evidence/milestone-c/storage/

- 01-03: IAM identity and permission verification.
- 23: S3 bucket configuration.
- 24: Versioning and previous version retrieval.
- 25: Anonymous access denial.
- 26: Boto3 workload identity.
- 27: Application image display.
- 28: PostgreSQL and S3 object key verification.


## 9. Additional Milestone C Test - S3 Failure Cleanup

- Related issue: #14
- Test ID: APP-06
- Execution date: 2026-12-19
- Environment: Deployed AWS EC2 application container
- Method: Flask Test Client and controlled fault injection
- Test input: Synthetic PNG image, 68 bytes

### Objective

Verify that an uploaded S3 image version is removed when
report insertion fails after a successful image upload.

### Procedure

1. Verify application and database health and record the existing reports.
2. Submit a synthetic report through the Flask Test Client.
3. Verify the uploaded S3 object and capture its version ID.
4. Simulate an insertion failure using unittest.mock.
5. Allow the actual application cleanup function to execute.
6. Verify that no versions or delete markers remain for the test key.
7. Confirm application health and preservation of existing report records.

### Results

| Verification | Expected | Actual | Result |
|---|---|---|---|
| S3 image upload | Object created | 68-byte object created | PASS |
| Insertion failure | Controlled exception | RuntimeError | PASS |
| HTTP response | 500 | 500 | PASS |
| Insertion function calls | 1 | 1 | PASS |
| Cleanup function calls | 1 | 1 | PASS |
| Remaining versions or markers | 0 | 0 | PASS |
| Existing report records | 4 | 4 | PASS |
| Application container | Healthy | Healthy | PASS |
| PostgreSQL container | Healthy | Healthy | PASS |
| Home endpoint | HTTP 200 | HTTP 200 | PASS |
| Search endpoint | HTTP 200 | HTTP 200 | PASS |

Test execution: 11:23:23 UTC.
Post-test verification: 11:24:14 UTC.

**Final result: PASS**

The S3 upload and version deletion were real AWS operations.
The database insertion failure was simulated within a separate
Python process. The running application and database services
were not stopped.

The four existing report IDs, item names, report types and image
keys remained unchanged.

This test verifies the controlled failure cleanup path but does
not establish successful cleanup for every possible failure.

### Supporting Evidence

- [S3 cleanup failure test](../evidence/milestone-c/final-testing/01-s3-cleanup-failure-test.png)
- [Post-cleanup verification](../evidence/milestone-c/final-testing/02-post-cleanup-verification.png)
