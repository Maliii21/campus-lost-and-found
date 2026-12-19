# Campus Lost and Found — Practical Demo Plan

## 1. Demonstration Preparation

### Quick Input Reference

| Prompt / value | What to enter | Where to find it |
|---|---|---|
| Enter EC2 Public IPv4 | Current EC2 public IPv4 (not your Wi-Fi IP) | EC2 → Instances → Public IPv4 address |
| Verified recovery device path | `/dev/` followed by the verified device NAME | Section 6, Step 5: match SERIAL to the new recovery volume ID |
| Project bucket name | `campus-lost-and-found-977776530981` if still present | `aws s3 ls` |
| Existing report image key | `reports/` followed by an existing filename | Section 7, Step 5 |

> **NOTE:** Run each input prompt separately, type only the requested value, and press Enter before continuing. Shell variables are session-specific. Examples are not guaranteed to remain valid.

### Terminal Preparation

Open two separate terminals in VS Code and keep both open throughout the demonstration.

| Terminal | Environment | Purpose |
|---|---|---|
| Terminal 1 | Local PowerShell | Network connectivity and security tests |
| Terminal 2 | EC2 SSH (Linux Bash) | Docker, PostgreSQL, EBS, IAM, S3, and monitoring |

**Local PowerShell prompt:**

```text
PS D:\Projects\campus-lost-and-found>
```

**EC2 SSH prompt:**

```text
[ec2-user@ip-10-0-1-45 campus-maryam-verification]$
```

Always verify the terminal environment before executing commands.

PowerShell commands such as `Invoke-RestMethod` and `Test-NetConnection` must not be executed inside the EC2 SSH session.

### Step 1 — Start AWS

**Environment: AWS Console**

1. Start AWS Academy Learner Lab.
2. Open AWS Console.
3. Select `us-east-1`.
4. Navigate to EC2 → Instances.
5. Start the project instance if stopped.
6. Wait until the instance is running and status checks pass.
7. Copy the current Public IPv4 address.

### Step 2 — Verify Client Public IP

**Environment: Terminal 1 — Local PowerShell**

```powershell
Invoke-RestMethod https://checkip.amazonaws.com
$EC2_IP = Read-Host "Enter EC2 Public IPv4"
```

> **INPUT NOTE:** At the EC2 IPv4 prompt, paste the current Public IPv4 address copied in Step 1, not the output of `checkip.amazonaws.com`.

### Step 3 — Verify Security Group

**Environment: AWS Console**

1. Navigate to EC2 → Instances and select the project instance.
2. Open Security → Security Group ID → Inbound Rules → Edit inbound rules.
3. Select **My IP** from the **Source type** dropdown for both rules.

| Type | Port | Source type |
|---|---|---|
| SSH | 22 | My IP |
| Custom TCP | 5000 | My IP |

4. Click Save rules.

Expected: Both rules contain the current authorized public IPv4 address with a `/32` suffix. Select My IP again if the client IP changes; it does not update automatically. Do not expose port 5432 or use `0.0.0.0/0`.

### Step 4 — Verify Network Connectivity

**Environment: Terminal 1 — Local PowerShell**

Reuse the `$EC2_IP` variable initialized in Step 2 in the same terminal.

```powershell
Invoke-RestMethod https://checkip.amazonaws.com

Test-NetConnection $EC2_IP -Port 22
Test-NetConnection $EC2_IP -Port 5000
```

Expected: `TcpTestSucceeded : True` for both ports.

Keep Terminal 1 open for the remaining network security tests.

### Step 5 — Connect to EC2

**Environment: Terminal 2 — Local PowerShell before SSH connection**

Open a new PowerShell terminal.

```powershell
$EC2_IP = Read-Host "Enter EC2 Public IPv4"

ssh -i "$HOME\.ssh\campus-lost-and-found-key.pem" "ec2-user@$EC2_IP"
```

> **INPUT NOTE:** Enter the same current EC2 public IPv4 again in this separate terminal. Verify that the PEM file exists at the indicated local path.

After successful authentication, Terminal 2 becomes an EC2 Linux Bash session.

Keep both terminals open throughout the demonstration.

### Step 6 — Prepare the Deployment Session

**Environment: EC2 SSH**

```bash
cd ~/campus-maryam-verification

dc() {
    docker compose -p campus-lost-and-found \
        -f compose.yaml \
        -f compose.aws.yaml "$@"
}
```

Run this function again whenever a new SSH session is opened.

### Step 7 — Verify Deployment Readiness

```bash
date -u
uptime
findmnt /mnt/ebs-data
systemctl is-active docker
dc ps
```

Expected:

- EBS volume mounted.
- Docker active.
- Application and database containers healthy.

```bash
for path in / /report /search; do
    curl -s -o /dev/null \
        -w "$path: %{http_code}\n" \
        "http://localhost:5000$path"
done
```

Expected: HTTP 200 for all three routes.

Open the website:

`http://EC2_PUBLIC_IP:5000`

---

## 2. Live Application Demonstration

**Environment: Web Browser**

**Rubric: Live Deployment & Docker**

1. Open the home page.
2. Open the Report page.
3. Submit a new report with an image.
4. Confirm successful submission.
5. Open the Search page.
6. Search for the newly submitted item.
7. Apply report type, category, and location filters.
8. Verify the report details and image.

### Live Test Data

| Field | Value |
|---|---|
| Item Name | Red Pencil Case |
| Report Type | Found |
| Category | Books & Stationery |
| Location | University Library |
| Description | A red pencil case containing pens and pencils, found near the library study area. |
| Image | Prepared synthetic image |

Use a unique item name if necessary.

Expected: The new report is stored and successfully retrieved with its image.

---

## 3. Docker and Container Cooperation

**Environment: EC2 SSH**

**Rubric: Live Deployment & Docker**

### Step 1 — Show Running Containers

```bash
dc ps
docker ps
```

Expected: Two running containers, application and PostgreSQL, both healthy.

### Step 2 — Show Compose Services

```bash
dc config --services
```

Expected:

- app
- db

### Step 3 — Show Container Logs

```bash
dc logs --tail=20 app db
```

Expected: Gunicorn startup messages and PostgreSQL readiness messages.

### Step 4 — Verify Health Checks

```bash
docker inspect "$(dc ps -q app)" \
--format '{{.State.Health.Status}}'

docker inspect "$(dc ps -q db)" \
--format '{{.State.Health.Status}}'
```

Expected: `healthy` for both containers.

### Step 5 — Verify Database Readiness

```bash
dc exec -T db sh -c \
'pg_isready -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

Expected: `accepting connections`.

### Step 6 — Verify Application Runs as Non-Root

```bash
dc exec -T app id
```

Expected: Application UID 10001, not root.

### Step 7 — Show Database Records

```bash
dc exec -T db sh -c \
'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
-c "SELECT id, item_name, report_type FROM reports ORDER BY id;"'
```

Expected: Existing reports and the newly submitted report.

### Step 8 — Show Database Storage Mapping

```bash
docker inspect "$(dc ps -q db)" \
--format '{{range .Mounts}}{{println .Source "->" .Destination}}{{end}}'
```

Expected:

`/mnt/ebs-data/postgres -> /var/lib/postgresql/data`

### Step 9 — Verify Database Persistence

Check the mount and database status before recreation:

```bash
findmnt /mnt/ebs-data
dc ps
dc ps -q db
```

Do not continue unless the EBS mount is correct and the database is healthy.

Record existing data:

```bash
dc exec -T db sh -c \
'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
-c "SELECT id, item_name, report_type FROM reports ORDER BY id;"'
```

Recreate the database container:

```bash
dc up -d --no-deps --force-recreate \
--wait --wait-timeout 120 db
```

Verify the new container:

```bash
dc ps -q db
dc ps
```

Verify the database records again:

```bash
dc exec -T db sh -c \
'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
-c "SELECT id, item_name, report_type FROM reports ORDER BY id;"'
```

Refresh the application search page.

Expected:

- Database container ID changes.
- Database becomes healthy.
- Existing reports remain available.

---

## 4. EC2 and Network Security

**Rubric: Network Security & IAM**

**Environment: Terminal 1 — Local PowerShell**

All NET-01, NET-02, and NET-03 connectivity commands must be executed in Terminal 1, not inside the EC2 SSH session.

If Terminal 1 has been reopened, initialize the EC2 IP variable again:

```powershell
$EC2_IP = Read-Host "Enter EC2 Public IPv4"
```

Use the current EC2 public IPv4 address from the AWS Console.

### Step 1 — Show AWS Infrastructure

**Environment: AWS Console**

Open and show:

- EC2 instance and status checks.
- Instance type: t3.small.
- VPC: 10.0.0.0/16.
- Public subnet: 10.0.1.0/24.
- Private subnet: 10.0.2.0/24.
- Internet Gateway.
- Public and private route tables.
- Security group inbound rules.

### Step 2 — NET-01: Allowed Application Access

**Environment: Authorized Local PowerShell**

```powershell
Test-NetConnection $EC2_IP -Port 5000
```

Expected: `TcpTestSucceeded : True`.

### Step 3 — NET-02: Blocked Database Access

```powershell
curl.exe --connect-timeout 5 -v "telnet://${EC2_IP}:5432"
```

Expected: Connection fails or times out.

### Step 4 — NET-03: Blocked Unauthorized SSH

Verify SSH from the authorized network:

```powershell
Invoke-RestMethod https://checkip.amazonaws.com
Test-NetConnection $EC2_IP -Port 22
```

Expected: True.

Prefer a second device on a different Internet connection to preserve the primary SSH session. Otherwise switch networks on the same device. Do not modify the security group. Confirm that the second public IP is outside all authorized rules.

```powershell
Invoke-RestMethod https://checkip.amazonaws.com
Test-NetConnection www.google.com -Port 443
curl.exe --connect-timeout 5 -v "telnet://${EC2_IP}:22"
```

Expected:

- Different client public IP.
- Internet connectivity available.
- EC2 SSH connection fails.

Return to the authorized network.

```powershell
Invoke-RestMethod https://checkip.amazonaws.com
Test-NetConnection $EC2_IP -Port 22
```

Expected: Authorized SSH connectivity restored.

If the original client IP changes, select My IP again for both inbound rules after completing the blocked-path test. If using a second device, verify SSH again from the original authorized device.

If using a second device, set `$EC2_IP` in its PowerShell session first. Reconnect to EC2 if necessary and repeat Section 1, Steps 5–6.

---

## 5. IAM Verification

**Environment: EC2 SSH**

**Rubric: Network Security & IAM**

### Step 1 — Verify AWS Identity

```bash
aws configure list
aws sts get-caller-identity
```

Expected: Temporary instance-role credentials and assumed LabRole identity.

### Step 2 — Demonstrate an Allowed Action

```bash
aws s3 ls
```

Expected: Successful bucket listing.

### Step 3 — Demonstrate Denied IAM Action

**Environment: Terminal 2 — EC2 SSH (Linux Bash)**

Retrieve the attached policy ARN:

```bash
POLICY_ARN=$(aws iam list-attached-role-policies --role-name LabRole --query "AttachedPolicies[?contains(PolicyName, 'VocLabPolicy2')].PolicyArn | [0]" --output text)

printf '%s\n' "$POLICY_ARN"
```

Verify that the returned value is a valid IAM policy ARN before proceeding.

> **NOTE:** `POLICY_ARN` is assigned automatically. Do not type an ARN manually or proceed if the result is empty or `None`.

Attempt the restricted IAM operation:

```bash
aws iam get-policy --policy-arn "$POLICY_ARN"
```

**Expected Result:**

- AccessDenied.
- Operation: iam:GetPolicy.
- Identity: assumed-role/LabRole.
- Reason: Explicit deny in an identity-based policy.

**Test Result: PASS**

The AccessDenied response is intentional and demonstrates that the LabRole cannot perform this restricted IAM operation.

Do not modify IAM permissions to bypass the restriction.

---

## 6. EBS Storage and Snapshot Recovery

**Environment: Terminal 2 — EC2 SSH (Linux Bash)**

Before starting, ensure that the deployment directory and the `dc` function are initialized as described in Section 1, Step 6.

### Step 1 — Verify Active EBS Storage

```bash
lsblk -o NAME,SIZE,FSTYPE,SERIAL,MOUNTPOINTS
findmnt /mnt/ebs-data
df -h /mnt/ebs-data
sudo ls -ld /mnt/ebs-data/postgres
```

Expected:

- Active data volume: 10 GiB.
- Filesystem: ext4.
- Mount point: `/mnt/ebs-data`.
- Mount mode: read-write.

### Step 2 — Verify Existing Snapshot

```bash
aws ec2 describe-snapshots \
--snapshot-ids snap-0f960404d2ab5e518 \
--region us-east-1 \
--query 'Snapshots[0].{State:State,Progress:Progress,Size:VolumeSize,Encrypted:Encrypted}' \
--output table
```

Expected:

- State: completed.
- Progress: 100%.
- Size: 10 GiB.
- Encrypted: True.

### Step 3 — Verify Current Deployment Before Recovery

```bash
dc ps

dc exec -T db sh -c \
'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
-c "SELECT COUNT(*) FROM reports;"'
```

Record the current number of reports for comparison after recovery.

### Step 4 — Create Temporary Recovery Volume

> **CHECK BEFORE RUN:** Verify the retained snapshot ID and the instance Availability Zone in AWS Console. The recovery volume must be created in the same AZ as the instance. `RECOVERY_VOL` is generated automatically; never reuse an earlier deleted volume ID.

```bash
RECOVERY_VOL=$(aws ec2 create-volume \
--snapshot-id snap-0f960404d2ab5e518 \
--availability-zone us-east-1a \
--volume-type gp3 \
--region us-east-1 \
--query 'VolumeId' \
--output text)

echo "$RECOVERY_VOL"
```

Wait until the volume becomes available:

```bash
aws ec2 wait volume-available \
--volume-ids "$RECOVERY_VOL" \
--region us-east-1
```

Verify the new volume:

```bash
aws ec2 describe-volumes \
--volume-ids "$RECOVERY_VOL" \
--region us-east-1 \
--query 'Volumes[0].{ID:VolumeId,State:State,AZ:AvailabilityZone,Size:Size,Encrypted:Encrypted}' \
--output table
```

Expected: A new encrypted 10 GiB volume in us-east-1a with state available.

Do not reuse the volume ID from a previous recovery test.

### Step 5 — Attach Recovery Volume

> **CHECK BEFORE RUN:** Confirm the instance ID is the current project EC2 instance. `/dev/sdg` is the requested AWS attachment name, not necessarily the Linux device name.

```bash
aws ec2 attach-volume \
--volume-id "$RECOVERY_VOL" \
--instance-id i-072e45bbff88917e8 \
--device /dev/sdg \
--region us-east-1

aws ec2 wait volume-in-use \
--volume-ids "$RECOVERY_VOL" \
--region us-east-1
```

Identify the attached device:

```bash
echo "$RECOVERY_VOL"
lsblk -o NAME,SIZE,FSTYPE,SERIAL,MOUNTPOINTS
```

Expected:

- Root volume remains unchanged.
- Active database volume remains mounted at `/mnt/ebs-data`.
- A new unmounted 10 GiB recovery device appears.

Match the new device serial number against `RECOVERY_VOL`, ignoring the hyphen in the volume ID.

Do not assume that the recovery device name is always `/dev/nvme2n1`.

### Step 6 — Mount Recovery Volume as Read-only

Enter the verified recovery device path.

```bash
read -r -p "Verified recovery device path: " RECOVERY_DEVICE
```

> **INPUT NOTE:** Match the new `RECOVERY_VOL` to the `SERIAL` column in Step 5 (ignore the hyphen after `vol`). Take the corresponding `NAME` and prepend `/dev/`. For example, if NAME is `nvme2n1`, type `/dev/nvme2n1` and press Enter. The device must be unmounted before this step. Do not assume the rehearsal device name will remain the same.

Never select the root device or the active database device.

```bash
sudo mkdir -p /mnt/ebs-recovery

sudo mount -o ro,noload "$RECOVERY_DEVICE" /mnt/ebs-recovery

findmnt /mnt/ebs-recovery
sudo ls -ld /mnt/ebs-recovery/postgres
findmnt /mnt/ebs-data
```

Expected:

- Recovery volume mounted at `/mnt/ebs-recovery`.
- Recovery mount mode: read-only.
- PostgreSQL data directory exists.
- Active EBS remains mounted in read-write mode.

### Step 7 — Prepare Recovery Volume for PostgreSQL

PostgreSQL requires write access during normal operation.

```bash
sudo umount /mnt/ebs-recovery && \
sudo mount -o rw "$RECOVERY_DEVICE" /mnt/ebs-recovery

findmnt /mnt/ebs-recovery
findmnt /mnt/ebs-data
```

Verify that the active and recovery mount points use different devices before continuing.

### Step 8 — Start Isolated Recovery Container

```bash
docker run -d \
--name campus-db-recovery \
--network none \
--mount type=bind,source=/mnt/ebs-recovery/postgres,target=/var/lib/postgresql/data \
postgres:16
```

Verify container startup:

```bash
docker ps
docker logs --tail=20 campus-db-recovery
docker exec campus-db-recovery pg_isready
```

Expected:

- Recovery container running.
- Existing database detected.
- Database initialization skipped.
- PostgreSQL accepting connections.
- Original application and database remain healthy.

The recovery container has no external network connectivity and no published ports.

### Step 9 — Verify Restored Database Records

```bash
DB_USER=$(dc exec -T db printenv POSTGRES_USER)
DB_NAME=$(dc exec -T db printenv POSTGRES_DB)

docker exec campus-db-recovery psql \
-U "$DB_USER" \
-d "$DB_NAME" \
-c "SELECT * FROM reports ORDER BY id;"
```

Expected restored record:

| Field | Value |
|---|---|
| ID | 1 |
| Item Name | EBS Test Backpack |
| Description | Synthetic record for EBS persistence testing |
| Category | Bags |
| Location | Engineering Building |
| Report Type | Lost |
| Created At | 2026-12-18 16:54:52.736835+00 |

The snapshot contains the database state at the time of backup, not reports created afterward.

Successful retrieval of the original record demonstrates snapshot recoverability.

### Step 10 — Remove Temporary Recovery Container

```bash
docker stop campus-db-recovery
docker rm campus-db-recovery
sudo sync
sudo umount /mnt/ebs-recovery
```

Verify the storage state:

```bash
lsblk -o NAME,SIZE,FSTYPE,SERIAL,MOUNTPOINTS
findmnt /mnt/ebs-data
echo "$RECOVERY_VOL"
```

Confirm that:

- The recovery container has been removed.
- The recovery device is no longer mounted.
- The active database volume remains mounted.
- RECOVERY_VOL identifies only the newly created temporary recovery volume.

Stop if any verification fails.

### Step 11 — Detach Temporary Recovery Volume

```bash
aws ec2 detach-volume \
--volume-id "$RECOVERY_VOL" \
--region us-east-1

aws ec2 wait volume-available \
--volume-ids "$RECOVERY_VOL" \
--region us-east-1
```

### Step 12 — Delete Temporary Recovery Volume

After verifying the temporary recovery volume ID:

```bash
aws ec2 delete-volume \
--volume-id "$RECOVERY_VOL" \
--region us-east-1

aws ec2 wait volume-deleted \
--volume-ids "$RECOVERY_VOL" \
--region us-east-1
```

Never delete the active database volume or the original snapshot.

### Step 13 — Verify Original Deployment After Recovery

```bash
lsblk
findmnt /mnt/ebs-data
dc ps

dc exec -T db sh -c \
'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
-c "SELECT COUNT(*) FROM reports;"'

curl -s -o /dev/null -w 'HTTP %{http_code}\n' \
http://localhost:5000/search
```

Expected:

- Temporary recovery device removed.
- Active EBS remains mounted.
- Application and database containers healthy.
- Database record count matches the pre-recovery count.
- Application returns HTTP 200.

### Rehearsal Results — December 19, 2026

| Verification | Result |
|---|---|
| Snapshot verification | PASS |
| Recovery volume creation | PASS |
| Recovery volume attachment | PASS |
| Read-only mount | PASS |
| Read-write mount | PASS |
| Isolated PostgreSQL container | PASS |
| Original snapshot record restored | PASS |
| Recovery container cleanup | PASS |
| Recovery volume cleanup | PASS |
| Active database records | 13 before / 13 after |
| Application health | Healthy |
| Database health | Healthy |
| Application response | HTTP 200 |

**Overall Recovery Test Result: PASS**

### Safety Rules

- Never format any existing volume.
- Never mount the active database volume as the recovery volume.
- Never detach or delete the active database volume.
- Never delete the retained snapshot.
- Never reuse a deleted recovery volume ID.
- Always verify device identity before mounting.
- Always remove temporary recovery resources after successful verification.
- Repeat the EC2 session initialization if the SSH connection is interrupted.

---

## 7. S3 Storage and Controlled Image Access

**Environment: EC2 SSH**

**Rubric: Storage, Recovery & Operations**

### Step 1 — Identify the Bucket

```bash
aws s3 ls

read -r -p "Project bucket name: " BUCKET
```

> **INPUT NOTE:** Type `campus-lost-and-found-977776530981` if it appears in the current `aws s3 ls` output. Otherwise verify the correct project bucket before continuing. Do not include `s3://`.

### Step 2 — Verify Versioning

```bash
aws s3api get-bucket-versioning \
--bucket "$BUCKET"
```

Expected: Enabled.

### Step 3 — Verify Public Access Block

```bash
aws s3api get-public-access-block \
--bucket "$BUCKET"
```

Expected: All four public access block settings are true.

### Step 4 — Verify Encryption

```bash
aws s3api get-bucket-encryption \
--bucket "$BUCKET"
```

Expected: SSE-S3 / AES256.

### Step 5 — Show Stored Images

```bash
aws s3 ls "s3://$BUCKET/reports/"
```

Expected: Stored report images.

### Step 6 — Show Object Versions

```bash
aws s3api list-object-versions \
--bucket "$BUCKET" \
--prefix tests/versioning-test.txt \
--query 'Versions[].{Version:VersionId,Latest:IsLatest,Size:Size}' \
--output table
```

Expected: Multiple versions of the previously tested object, if retained.

### Step 7 — Generate a Presigned URL

```bash
read -r -p "Existing report image key: " IMAGE_KEY

aws s3 presign "s3://$BUCKET/$IMAGE_KEY" \
--expires-in 300 \
--region us-east-1
```

Enter an existing object key from Step 5, including the `reports/` prefix.

> **INPUT NOTE:** Example: `reports/d85c582d6a3641108afaeea0b4606bb3.jpg`. Use this only if it still appears in the listing; otherwise choose another existing image. Enter the key only, not a URL.

### Step 8 — Verify the Presigned URL in the Browser

**Environment: Local Browser**

1. Copy the entire generated URL.
2. Open it in the browser immediately, within its 300-second validity period.
3. Confirm that the expected report image is displayed.

Expected: The private image is accessible using the temporary signed URL without making the bucket public. URL generation alone does not complete this test.

If the URL has expired, generate a new one using Step 7. Do not publish or record the generated URL.

---

## 8. Infrastructure Automation

**Environment: Terminal 2 — EC2 SSH (Linux Bash)**

### Step 1 — Verify AWS CLI and Script

```bash
aws --version
head -n 60 scripts/inspect-infrastructure.sh
```

### Step 2 — Normalize Line Endings and Validate Syntax

```bash
sed -i 's/\r$//' scripts/inspect-infrastructure.sh

bash -n scripts/inspect-infrastructure.sh

echo "Syntax check exit code: $?"
```

Expected:

```text
Syntax check exit code: 0
```

The line-ending normalization prevents Windows CRLF compatibility issues when executing the script on Linux.

Do not continue if the syntax check fails.

### Step 3 — Verify Project Bucket Variable

```bash
echo "$BUCKET"
```

Expected:

```text
campus-lost-and-found-977776530981
```

If the variable is empty, initialize it again:

```bash
aws s3 ls
read -r -p "Project bucket name: " BUCKET
```

### Step 4 — Execute Infrastructure Inspection

> **CHECK BEFORE RUN:** Confirm the region, instance ID, and original active EBS volume ID. Use the volume mounted at `/mnt/ebs-data`, never the temporary recovery volume. `$BUCKET` must already be set in this SSH session.

```bash
bash scripts/inspect-infrastructure.sh \
us-east-1 \
i-072e45bbff88917e8 \
vol-0f12d1b222c156d06 \
"$BUCKET"

echo "Script exit code: $?"
```

Expected:

- AWS identity verified.
- EC2 instance running.
- VPC and subnets displayed.
- Security groups inspected.
- Active EBS volume in use.
- EBS snapshot completed.
- S3 versioning enabled.
- S3 public access blocked.
- S3 object versions displayed.

Final output:

```text
SUCCESS: All inspection commands completed.
No AWS resources were modified.
Script exit code: 0
```

**Rehearsal Result — December 19, 2026: PASS**

The script successfully inspected the deployed AWS infrastructure using the EC2 instance IAM role.

The script performs read-only AWS inspection operations. It does not create, modify, or delete AWS resources.

Note: Security group output shows protocols and ports, but does not independently verify source CIDR restrictions. These are verified separately in the Network Security section.

---

## 9. Monitoring

**Environment: EC2 SSH**

```bash
uptime
free -h
df -h
docker stats --no-stream
```

Show:

- System uptime and load.
- Available memory.
- Disk usage.
- Container CPU and memory usage.

**Environment: AWS Console**

EC2 → Monitoring or CloudWatch.

Show:

- CPUUtilization.
- NetworkIn.
- NetworkOut.

---

## 10. Controlled Failure and Recovery

**Environment: EC2 SSH**

**Rubric: Storage, Recovery & Operations**

### Step 1 — Verify Baseline

```bash
dc ps

curl -s -o /dev/null \
-w 'HTTP %{http_code}\n' \
http://localhost:5000/
```

Expected: Both containers healthy and HTTP 200.

Record database rows before failure:

```bash
dc exec -T db sh -c \
'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
-c "SELECT id, item_name, report_type FROM reports ORDER BY id;"'
```

### Step 2 — Stop the Application Container

```bash
dc stop app
```

### Step 3 — Diagnose the Failure

```bash
dc ps -a
dc logs --tail=20 app

curl --connect-timeout 5 -s -o /dev/null \
-w 'HTTP %{http_code}\n' \
http://localhost:5000/
```

Expected:

- Application container stopped.
- Database container remains running.
- HTTP request fails.

### Step 4 — Recover the Application

```bash
dc start app
dc ps
```

Repeat `dc ps` every few seconds until both `app` and `db` show `(healthy)`. Do not proceed to Step 5 while the application is still starting. If it does not become healthy, inspect `dc logs --tail=50 app` and diagnose the issue before continuing.

### Step 5 — Verify Recovery

```bash
dc ps

curl -s -o /dev/null \
-w 'HTTP %{http_code}\n' \
http://localhost:5000/search
```

Expected: Both containers healthy and HTTP 200.

Verify the same database rows after recovery:

```bash
dc exec -T db sh -c \
'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
-c "SELECT id, item_name, report_type FROM reports ORDER BY id;"'
```

Refresh the browser and confirm that the existing reports remain available.

---

## 11. Cost and Cleanup

**Environment: GitHub**

Open:

`docs/cost/final-cost-analysis.md`

Show the estimated cost table and documented assumptions.

Estimated project cost: approximately $6.32.

Open the operations documentation and show the cleanup procedure.

Do not execute destructive cleanup commands during the discussion.

---

## 12. Final Evidence

Open the following files:

- `docs/architecture/final-architecture.png`
- `docs/architecture/architecture-rationale.md`
- `docs/research/decision-01.md`
- `docs/research/decision-02.md`
- `docs/research/decision-03.md`
- `docs/research/experiment-results.md`
- `tests/final-test-results.md`
- `tests/defect-log.md`
- `docs/report/Final-Technical-Report.pdf`
- `docs/contribution-log.md`

Show relevant GitHub issues, pull requests, commits, and experimental results for each member.

Show the final results:

| Test | Result |
|---|---|
| T1 — Reachability | PASS |
| T2 — Container Cooperation | PASS |
| T3 — Persistence | PASS |
| T4 — Storage Protection | PASS |
| T5 — Recovery | PASS |
| T6 — Security | PASS |
| T7 — Automation | PASS |
| T8 — Operational Failure | PASS |

Additional APP-06 and NET-03 verification: PASS.

These are previously documented results. Distinguish them from tests repeated live during the discussion.

---

## 13. Emergency Troubleshooting Commands

### Website or SSH Unavailable — Local PowerShell

```powershell
Invoke-RestMethod https://checkip.amazonaws.com
Test-NetConnection $EC2_IP -Port 22
Test-NetConnection $EC2_IP -Port 5000
```

Check the EC2 public IP and security group.

### Container or Application Failure — EC2 SSH

```bash
systemctl status docker --no-pager
dc ps -a
dc logs --tail=50 app
dc logs --tail=50 db
```

### Database or Persistence Failure

```bash
findmnt /mnt/ebs-data
lsblk
df -h /mnt/ebs-data
```

### Resource Usage

```bash
free -h
uptime
docker stats --no-stream
```

### IAM or S3 Failure

```bash
aws sts get-caller-identity
aws s3 ls
```

### Safety Rules

- Never expose credentials or `.env` contents.
- Never expose PostgreSQL publicly.
- Never open SSH to unrestricted public access.
- Never execute `docker compose down -v`.
- Never format or delete the active EBS volume.
- Never delete the recovery snapshot during the demonstration.
- Perform cleanup only after the discussion and submission are complete.