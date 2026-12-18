# Persistence and Recovery Test Results

## 1. Test Information

- Project: Campus Lost-and-Found
- Related issue: #11
- Requirement: R4
- Mandatory tests: T3 and T5
- Execution date: 2026-12-18
- Environment: AWS Academy Learner Lab
- Region: us-east-1

## 2. Test Environment

| Component | Configuration |
|---|---|
| EC2 instance | i-072e45bbff88917e8 |
| Database | PostgreSQL 16 |
| Storage | Encrypted 10 GiB gp3 EBS |
| Filesystem | ext4 |
| Mount point | /mnt/ebs-data |
| Database directory | /mnt/ebs-data/postgres |
| Compose configuration | compose.yaml and compose.aws.yaml |

## 3. Synthetic Test Record

| Field | Value |
|---|---|
| ID | 1 |
| Item name | EBS Test Backpack |
| Description | Synthetic record for EBS persistence testing |
| Category | Bags |
| Location | Engineering Building |
| Report type | Lost |
| Image key | NULL |
| Created at | 2026-12-18 16:54:52.736835+00 |

## 4. EBS Configuration Verification

| ID | Objective | Procedure | Expected | Actual | Result |
|---|---|---|---|---|---|
| EBS-01 | Verify volume | DescribeVolumes and lsblk | Separate encrypted volume | 10 GiB encrypted gp3 | PASS |
| EBS-02 | Verify mount | findmnt | Correct ext4 mount | /mnt/ebs-data mounted | PASS |
| EBS-03 | Verify persistent configuration | fstab verification and mount -a | Mount restored | Successful | PASS |
| EBS-04 | Verify permissions | Container write test | PostgreSQL can write | Write test successful | PASS |
| EBS-05 | Verify Docker dependency | Inspect systemd configuration | EBS mount dependency | Dependency configured | PASS |
| EBS-06 | Verify database integration | Inspect container mounts | EBS bind mount | Correct source and destination | PASS |

## 5. T3 - Persistence Testing

### Container Recreation

Procedure:

1. Insert the synthetic database record.
2. Record its fields and container ID.
3. Force recreation of the PostgreSQL container.
4. Verify database health.
5. Retrieve the original record.

Expected result:
A new container retains the original database record.

Actual result:
The PostgreSQL container ID changed and all original
record fields and timestamps were preserved.

Result: PASS.

### EC2 Stop/Start

Procedure:

1. Checkpoint PostgreSQL.
2. Stop the EC2 instance.
3. Start the instance again.
4. Reconnect through SSH.
5. Verify the EBS mount and Docker service.
6. Retrieve the synthetic record.

Expected result:
The EBS volume mounts automatically and PostgreSQL
retains the original record.

Actual result:
The EBS mount and Docker service recovered automatically.
PostgreSQL became healthy and the original record
remained unchanged.

Result: PASS.

## 6. T5 - Snapshot and Restore Testing

| ID | Objective | Procedure | Expected | Actual | Result |
|---|---|---|---|---|---|
| REC-01 | Prepare consistent backup | Stop PostgreSQL and sync | Clean shutdown | Confirmed | PASS |
| REC-02 | Create snapshot | CreateSnapshot | Completed snapshot | Completed, 100% | PASS |
| REC-03 | Restore separate volume | CreateVolume from snapshot | New encrypted volume | Successful | PASS |
| REC-04 | Mount recovered data | Attach and mount separate device | Existing ext4 filesystem | Mounted successfully | PASS |
| REC-05 | Verify recovered files | Inspect PostgreSQL directory | Database files present | PG_VERSION, base and pg_wal present | PASS |
| REC-06 | Start recovered database | Isolated recovery container | Existing database starts | Ready to accept connections | PASS |
| REC-07 | Verify recovered record | SQL SELECT | Exact original record | All fields matched | PASS |
| REC-08 | Restart original database | Compose startup | Healthy database | Healthy | PASS |

Snapshot ID:

    snap-0f960404d2ab5e518

Recovery volume ID:

    vol-062747b354b347b06

The temporary recovery container was removed and the
recovery volume deletion command completed without
reported errors.

The original volume was retained.

## 7. Mandatory Test Assessment

| Mandatory Test | Result |
|---|---|
| T3 - Persistent storage | PASS |
| T5 - Backup and recovery | PASS |

## 8. Limitations

- Missing-mount negative testing was not performed.
- Recovery was verified using one synthetic database record.
- The recovery volume deletion was not independently
  confirmed through a subsequent DescribeVolumes request.
- The snapshot covers PostgreSQL data, not S3 objects.
- Recovery time and production-scale performance were
  not formally measured.

## 9. Evidence

Directory: evidence/milestone-c/storage/

- 04-12: EBS preparation and PostgreSQL integration.
- 13-14: Container recreation persistence.
- 15-17: EC2 stop/start persistence.
- 18-22: Snapshot creation, restoration and recovered record.

See ../docs/operations/backup-restore.md for the
recovery procedure.
