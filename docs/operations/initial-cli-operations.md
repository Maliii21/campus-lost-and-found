# Initial AWS CLI Operations

## 1. Project Information

- Project: Campus Lost-and-Found
- Responsible Member: Andrew Gamal
- Related Issue: #7
- Milestone: B
- Execution Date: December 18, 2026
- Region: us-east-1
- Environment: AWS Academy Learner Lab

## 2. Objective

Verify the deployed AWS infrastructure using authorized, read-only AWS CLI operations and establish a repeatable infrastructure inspection workflow.

## 3. Initial CLI Operations

Before running the inspection commands, configure the authorized AWS profile and project resource variables:

```powershell
$env:AWS_PROFILE = "andrew-lab"
$VpcId = "vpc-022dac1d4884cc6d5"
$AccountId = aws sts get-caller-identity --query Account --output text
$BucketName = "campus-lost-and-found-$AccountId"
```

Use the corresponding resource identifiers if the infrastructure is redeployed.

### 3.1 EC2 Instance Inspection

```powershell
aws ec2 describe-instances --query "Reservations[].Instances[].{ID:InstanceId,Type:InstanceType,State:State.Name,AZ:Placement.AvailabilityZone}" --output table --no-cli-pager
```

**Expected result:** The project EC2 instance is listed with its configuration and operational state.

**Actual result:** One running t3.small instance was identified in us-east-1a.

**Status:** PASS.

### 3.2 EBS Volume Inspection

```powershell
aws ec2 describe-volumes --query "Volumes[].{ID:VolumeId,Size:Size,Type:VolumeType,State:State,Encrypted:Encrypted}" --output table --no-cli-pager
```

**Expected result:** The root and persistent data volumes are listed.

**Actual result:** An 8 GiB gp3 root volume and a 10 GiB encrypted gp3 data volume were identified. Both volumes were in use. The root volume was not encrypted.

**Status:** PASS.

### 3.3 VPC and Subnet Inspection

```powershell
aws ec2 describe-vpcs --output table --no-cli-pager

aws ec2 describe-subnets --filters "Name=vpc-id,Values=$VpcId" --output table --no-cli-pager
```

**Expected result:** The project VPC and its public and private subnets are available.

**Actual result:**

| Resource | Configuration |
|---|---|
| Project VPC | 10.0.0.0/16 |
| Public subnet | 10.0.1.0/24 |
| Private subnet | 10.0.2.0/24 |
| Availability Zone | us-east-1a |

Automatic public IPv4 assignment was enabled for the public subnet and disabled for the private subnet.

**Status:** PASS.

### 3.4 Security Group Inspection

```powershell
aws ec2 describe-security-groups --filters "Name=vpc-id,Values=$VpcId" --output json --no-cli-pager
```

**Expected result:** Application security group rules permit authorized SSH and application access without exposing PostgreSQL.

**Actual result:** The application security group permitted TCP ports 22 and 5000 from the authorized IPv4 address range. No inbound rule exposed PostgreSQL port 5432.

**Status:** PASS.

### 3.5 S3 Inspection

```powershell
aws s3api get-bucket-versioning --bucket $BucketName

aws s3api get-public-access-block --bucket $BucketName

aws s3api list-object-versions --bucket $BucketName
```

**Expected result:** The project bucket has versioning and public access protection enabled.

**Actual result:** Versioning was enabled, all four Block Public Access settings were enabled, and three object versions were listed.

**Status:** PASS.

### 3.6 Snapshot Inspection

```powershell
aws ec2 describe-snapshots --owner-ids self --output table --no-cli-pager
```

**Expected result:** The project data volume backup is available.

**Actual result:** One completed encrypted snapshot associated with the 10 GiB data volume was identified.

**Status:** PASS.

## 4. Reusable Inspection Script

The initial operations were consolidated into:

`scripts/inspect-infrastructure.sh`

The script accepts configurable AWS region, EC2 instance ID, EBS volume ID and S3 bucket name parameters.

It validates inputs, verifies AWS authentication and performs read-only infrastructure inspection.

Successful execution and invalid-input handling were verified.

Detailed usage and automation results are documented in `docs/operations/aws-cli-operations.md`.

## 5. Initial Monitoring and Budget Review

EC2 health checks and CloudWatch metrics were inspected successfully.

The Learner Lab budget was reviewed, and cost control measures were documented.

Supporting documentation:

- `docs/operations/monitoring.md`
- `docs/cost/budget-tracking.md`

## 6. AWS Academy Restrictions

All operations were performed using authorized temporary credentials.

No destructive AWS operation was required for the initial inspection.

No permission-related failures were encountered during the successful read-only inspection. This does not establish unrestricted AWS permissions.

Temporary credential expiration and Learner Lab permission restrictions remain operational considerations.

## 7. Evidence

Evidence directory: `evidence/milestone-b/cli-operations/`

- `01-aws-cli-identity.png`
- `02-ec2-ebs-inspection.png`
- `03a-network-inspection.png`
- `03b-security-group-inspection.png`
- `04a-s3-inspection.png`
- `04b-snapshot-inspection.png`

## 8. Conclusion

The initial AWS CLI inspection successfully verified EC2, EBS, VPC, subnet, security group, snapshot and S3 configurations.

The results established a baseline for subsequent automation, monitoring, cost analysis and cleanup planning.
