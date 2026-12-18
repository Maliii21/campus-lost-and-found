# EBS Storage Plan

## 1. Purpose

Related issues: #5 and #11.

Amazon EBS provides persistent block storage for the
PostgreSQL database used by Campus Lost-and-Found.

Report metadata and S3 object keys are stored in PostgreSQL.
Uploaded images are stored separately in Amazon S3.

## 2. Storage Design

| Parameter | Selected Configuration |
|---|---|
| Volume type | gp3 |
| Capacity | 10 GiB |
| Region | us-east-1 |
| Availability Zone | us-east-1a |
| Encryption | Enabled |
| File system | ext4 |
| Mount point | /mnt/ebs-data |
| PostgreSQL directory | /mnt/ebs-data/postgres |
| Container integration | Direct bind mount |

## 3. Persistence Strategy

The database uses a separate EBS data volume rather than
the EC2 root volume or the container writable layer.

Local development retains the Docker named volume.
AWS deployment uses compose.aws.yaml to override the
PostgreSQL storage configuration.

The volume is mounted persistently using its filesystem UUID.

Docker startup depends on the EBS mount being available.

## 4. Backup and Recovery Strategy

1. Stop PostgreSQL gracefully.
2. Synchronize pending filesystem writes.
3. Create an EBS snapshot.
4. Wait for snapshot completion.
5. Restore the snapshot to a separate EBS volume.
6. Attach and mount the recovery volume separately.
7. Verify recovered PostgreSQL data.
8. Remove temporary recovery resources.
9. Restart the original database.

The original data volume must not be overwritten.

## 5. Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Container removal | Store database files outside the container |
| Missing EBS mount | Docker mount dependency |
| Incorrect disk formatting | Verify volume serial before formatting |
| Database inconsistency | Graceful database shutdown before backup |
| Accidental data overwrite | Use a separate recovery volume |
| Unnecessary storage costs | Remove temporary recovery resources |

## 6. Implementation Status

Implemented and verified on 2026-12-18.

See ebs-configuration.md and
../operations/backup-restore.md for implementation details.
