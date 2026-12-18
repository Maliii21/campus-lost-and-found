# AWS Resource Cleanup Checklist

## 1. Project Information

- Project: Campus Lost-and-Found
- Responsible Member: Andrew Gamal
- Related Issue: #13
- Milestone: C
- Region: us-east-1
- Inventory Date: December 18, 2026
- Environment: AWS Academy Learner Lab

## 2. Resource Inventory

| Resource | Identifier / Configuration | Observed State |
|---|---|---|
| EC2 | i-072e45bbff88917e8 | Running |
| Root EBS | vol-09db99eeb0043caaf | 8 GiB, in-use |
| Data EBS | vol-0f12d1b222c156d06 | 10 GiB, in-use |
| Recovery volume | vol-062747b354b347b06 | No longer present |
| Snapshot | snap-0f960404d2ab5e518 | Completed |
| VPC | vpc-022dac1d4884cc6d5 | Available |
| Public subnet | subnet-0d0f4225556083310 | Retained |
| Private subnet | subnet-03544e44651f7cc0b | Retained |
| Application security group | sg-0e1bfbbfed6c89780 | Retained |
| Default security group | sg-0959aab37f701a28a | Retained |
| Main route table | rtb-0518dc950a55cc4ae | Retained |
| Public route table | rtb-047c5e5dcfd4b271f | Retained |
| Private route table | rtb-067e338855e98d0c5 | Retained |
| Internet gateway | igw-06954cb82237ddbf7 | Attached |
| Public IPv4 | Automatically assigned | In use |
| Elastic IP | None | Not allocated |
| NAT gateway | None in project VPC | Not deployed |
| S3 bucket | campus-lost-and-found-\<account-id> | Private and versioned |
| S3 object versions | Three versions | Retained |
| S3 delete markers | None | Verified |
| IAM instance profile | LabInstanceProfile | AWS Academy managed |

## 3. Temporary Shutdown Procedure

When the application is not required:

- [ ] Confirm that no team member is using the deployment.
- [ ] Stop the EC2 instance through the AWS Console or authorized CLI.
- [ ] Verify that the instance reaches the stopped state.
- [ ] Preserve the EBS volumes, snapshot and S3 bucket.
- [ ] Record the shutdown date and notify the team.

When restarting, retrieve the current public IPv4 address and verify the EBS mount, Docker services, application health and database availability.

## 4. Resources That May Continue Generating Charges

Stopping EC2 reduces compute charges and normally releases its automatically assigned public IPv4 address.

The following resources may continue generating charges:

- Root and data EBS volumes.
- Retained EBS snapshots.
- Current and noncurrent S3 object versions.

Additional costs may arise from requests, data transfer and T3 Unlimited surplus CPU credits during operation.

## 5. Final Teardown Procedure

Permanent cleanup must only occur after team authorization and completion of the demonstration, evidence collection and submission requirements.

### Stage A — Preparation

- [ ] Obtain team approval.
- [ ] Confirm that required evidence and source code are preserved.
- [ ] Identify required backups and retention requirements.
- [ ] Confirm the AWS account, region and project resource identifiers.

### Stage B — Compute and Storage

- [ ] Stop application services gracefully.
- [ ] Terminate the project EC2 instance.
- [ ] Verify termination and inspect remaining EBS volumes.
- [ ] Delete unnecessary detached project EBS volumes.
- [ ] Delete project snapshots when no longer required.
- [ ] Remove all S3 object versions and delete markers.
- [ ] Verify that the S3 bucket is empty before deleting it.
- [ ] Delete the empty project S3 bucket after team authorization.

### Stage C — Networking

- [ ] Release project Elastic IP allocations, if any.
- [ ] Verify that dependent network interfaces have been removed.
- [ ] Remove custom security groups when no longer referenced.
- [ ] Remove custom route table associations and route tables.
- [ ] Delete the public and private subnets.
- [ ] Detach and delete the project Internet Gateway.
- [ ] Delete the project VPC.

The default security group and main route table are removed with the project VPC. AWS Academy managed IAM resources and unrelated default infrastructure must not be deleted.

### Stage D — Final Verification

- [ ] Verify that no project EC2 instance remains active.
- [ ] Verify that no unnecessary project EBS volumes or snapshots remain.
- [ ] Verify that the project S3 bucket has been removed.
- [ ] Verify that no project Elastic IP or NAT gateway remains.
- [ ] Verify that the project VPC has been removed.
- [ ] Review the Learner Lab budget and record the cleanup results.

## 6. Cleanup Validation

| Validation | Expected Result | Actual Result | Status |
|---|---|---|---|
| Recovery volume inspection | Temporary volume absent | Only root and data volumes listed | PASS |
| Elastic IP inspection | No allocated addresses | Empty result | PASS |
| NAT gateway inspection | No project NAT gateway | Empty result | PASS |
| Snapshot inspection | Required backup retained | One completed snapshot | PASS |
| S3 version inspection | Required objects retained | Three object versions | PASS |
| S3 delete marker inspection | No delete markers | None returned | PASS |
| Network inventory | Project network identified | Resources successfully listed | PASS |

The cleanup plan was validated through read-only resource inspection. The temporary recovery volume was previously removed during the storage recovery test, and its absence was confirmed during this inspection.

## 7. Execution Status and Limitations

The resource inventory and non-destructive cleanup validation were completed successfully on December 18, 2026.

Permanent teardown has not been executed because the deployment is still required for project demonstration and submission.

No additional disposable resources were created for cleanup testing.

Final deletion remains subject to team authorization and AWS Academy permissions. Any denied cleanup operation must be documented and reported to the instructor if necessary.