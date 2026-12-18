# AWS CLI Operations and Infrastructure Automation

## 1. Project Information

- Project: Campus Lost-and-Found
- Responsible Member: Andrew Gamal
- Related Issue: #13
- Milestone: C
- Requirements: R7, R8 and T7
- Execution Date: December 18, 2026
- Region: us-east-1
- Environment: AWS Academy Learner Lab

## 2. Objective

Automate repeatable AWS infrastructure inspection using AWS CLI v2 and a reusable Bash script with configurable inputs, input validation and safe error handling.

## 3. AWS CLI Operations

The following operations were successfully performed using authorized temporary AWS credentials.

| AWS Service | Operation | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| STS | Get caller identity | Valid authentication | Identity returned | PASS |
| EC2 | Describe instances | Project instance identified | Running t3.small | PASS |
| EC2 | Describe instance status | Healthy infrastructure | All three status checks passed | PASS |
| VPC | Describe VPCs and subnets | Expected network configuration | Public and private subnets verified | PASS |
| EC2 | Describe security groups | Restricted inbound access | Ports 22 and 5000 restricted | PASS |
| EBS | Describe volumes | Root and data volumes attached | Both volumes in use | PASS |
| EBS | Describe snapshots | Completed backup available | One completed encrypted snapshot | PASS |
| S3 | Get bucket versioning | Versioning enabled | Enabled | PASS |
| S3 | Get public access block | Public access blocked | All four settings enabled | PASS |
| S3 | List object versions | Current and previous versions available | Three versions returned | PASS |

Detailed initial inspection commands are documented in `docs/operations/initial-cli-operations.md`.

## 4. Automation Script

### 4.1 Script Location

`scripts/inspect-infrastructure.sh`

### 4.2 Purpose

The script consolidates infrastructure inspection commands into a single repeatable workflow.

It inspects EC2, VPC, subnets, security groups, EBS volumes, snapshots and S3 configurations without modifying AWS resources.

### 4.3 Dependencies

- AWS CLI v2.
- Bash.
- Valid and authorized AWS credentials.
- Network connectivity to AWS service endpoints.
- Required read-only AWS permissions.

### 4.4 Input Parameters

| Parameter | Description |
|---|---|
| REGION | AWS deployment region |
| INSTANCE_ID | Target EC2 instance identifier |
| VOLUME_ID | Target EBS volume identifier |
| BUCKET_NAME | Project S3 bucket name |

The script requires all four parameters and performs basic format validation before executing AWS operations.

### 4.5 Usage

```bash
bash scripts/inspect-infrastructure.sh REGION INSTANCE_ID VOLUME_ID BUCKET_NAME
```

For the Windows PowerShell environment used during testing:

```powershell
$env:AWS_PROFILE = "andrew-lab"

$GitBash = "D:\Git\bin\bash.exe"

$env:MSYS2_ARG_CONV_EXCL = "*"

$AccountId = aws sts get-caller-identity --query Account --output text

$BucketName = "campus-lost-and-found-$AccountId"

& $GitBash scripts/inspect-infrastructure.sh us-east-1 i-072e45bbff88917e8 vol-0f12d1b222c156d06 $BucketName

$LASTEXITCODE
```

The Git Bash executable path may differ between workstations.

### 4.6 Expected Output

The script displays:

- Execution timestamp and selected region.
- Authentication verification.
- EC2 instance configuration.
- VPC and subnet information.
- Security group configuration.
- EBS volume configuration and attachment.
- Snapshot information.
- S3 versioning and public access settings.
- S3 object versions.
- Final execution status.

Successful execution returns exit code 0.

## 5. Input Validation and Error Handling

The script includes:

- Required argument count validation.
- Basic AWS resource identifier format validation.
- AWS CLI dependency verification.
- AWS authentication verification.
- Explicit region selection.
- Strict Bash error handling.
- Error messages and nonzero exit codes.
- Comments explaining the inspection workflow.

No AWS credentials are embedded in the script.

The script contains no resource creation, modification or deletion commands.

## 6. Automation Testing

### Test T7.1 — Missing Arguments

**Input:**

```powershell
& $GitBash scripts/inspect-infrastructure.sh

$LASTEXITCODE
```

**Expected result:** Usage error and nonzero exit code.

**Actual result:** Required arguments were rejected and exit code 1 was returned.

**Status:** PASS.

### Test T7.2 — Invalid Instance Identifier

**Input:**

```powershell
& $GitBash scripts/inspect-infrastructure.sh us-east-1 invalid-instance vol-0f12d1b222c156d06 $BucketName

$LASTEXITCODE
```

**Expected result:** Invalid instance identifier rejected before infrastructure inspection.

**Actual result:** Input validation rejected the identifier and returned exit code 1.

**Status:** PASS.

### Test T7.3 — Successful Infrastructure Inspection

**Execution date:** December 18, 2026.

**Execution time:** 19:55:35 UTC.

**Expected result:** Successful authentication and completion of all read-only inspection operations.

**Actual result:** The script returned the expected infrastructure information, displayed its success message and returned exit code 0.

**Status:** PASS.

### Test T7.4 — Independent Team Member Execution

**Executed by:** Maryam Elhabal.

**Execution date:** December 18, 2026.

**Execution time:** 20:27:56 UTC.

**Expected result:** Another authorized team member successfully executes the script using documented instructions.

**Actual result:** Maryam executed the inspection script from her separate project workspace. All inspection commands completed successfully, and exit code 0 was returned. No AWS resources were modified.

The test was performed on the same physical workstation using the same authorized AWS Learner Lab environment and local AWS profile. It demonstrates execution by another team member but does not establish portability across different machines or AWS accounts.

**Status:** PASS.

## 7. CLI Compared with AWS Console

| AWS CLI | AWS Console |
|---|---|
| Repeatable commands | Interactive graphical interface |
| Supports automation | Suitable for visual inspection |
| Produces structured output | Provides graphical resource information |
| Requires command knowledge | Easier for initial manual exploration |
| Requires credential configuration | Uses authenticated browser sessions |

The CLI was selected for repeatable inspection and automation, while the Console remains useful for manual administration and budget monitoring.

## 8. Restrictions and Limitations

The AWS Academy environment uses temporary credentials and restricted permissions.

No permission-related failures were encountered during the successful script execution.

The script verifies command completion and displays infrastructure configuration. It does not automatically establish full security compliance or validate every architectural requirement.

Input validation tests were completed, but a deliberately induced AWS service failure was not tested.

Independent team member execution was completed successfully on the same workstation and authorized AWS environment. Cross-machine portability was not tested.

## 9. Evidence

Evidence directory: `evidence/milestone-c/operations/`

- `01-script-input-validation.png`
- `02a-script-success-start.png`
- `02b-script-success-end.png`
- `11-independent-script-execution.png`

## 10. Conclusion

The reusable infrastructure inspection script successfully completed authorized AWS CLI operations across multiple AWS services.

The script demonstrated repeatability, configurable inputs, input validation and non-destructive operation.

Both the primary automation test and the independent team member execution passed successfully.

**Final T7 Status: PASS.**