# Backup and Restore Procedure

## 1. Overview

- Project: Campus Lost-and-Found
- Related issue: #11
- Test date: 2026-12-18
- Region: us-east-1
- Availability Zone: us-east-1a

The objective is to verify that PostgreSQL data can be
recovered from an EBS snapshot without overwriting the
original database volume.

## 2. Backup Preparation

PostgreSQL was stopped gracefully before snapshot creation.

    docker compose -f compose.yaml -f compose.aws.yaml stop -t 60 db
    sudo sync

The PostgreSQL logs confirmed a successful database shutdown.

## 3. Snapshot Creation

Original volume:

    vol-0f12d1b222c156d06

Snapshot creation command:

    aws ec2 create-snapshot --region us-east-1 --volume-id vol-0f12d1b222c156d06 --description "Campus Lost-and-Found PostgreSQL backup"

Actual snapshot:

    snap-0f960404d2ab5e518

Completion was verified using:

    aws ec2 wait snapshot-completed --region us-east-1 --snapshot-ids snap-0f960404d2ab5e518

The snapshot reached completed status with 100% progress
and encryption enabled.

## 4. Restore to a Separate Volume

A new encrypted 10 GiB gp3 volume was created from the
snapshot in us-east-1a.

    aws ec2 create-volume --region us-east-1 --availability-zone us-east-1a --snapshot-id snap-0f960404d2ab5e518 --volume-type gp3 --size 10 --encrypted

Recovery volume:

    vol-062747b354b347b06

The volume was attached to the existing EC2 instance
and identified using its device serial.

Original device: /dev/nvme1n1
Recovery device: /dev/nvme2n1

The restored filesystem was not formatted.

## 5. Recovery Mount

The recovered filesystem was initially mounted read-only.

    sudo mkdir -p /mnt/ebs-recovery
    sudo mount -o ro,noload /dev/nvme2n1 /mnt/ebs-recovery

PostgreSQL files and ownership were verified.

The recovery volume was then remounted read-write
to allow PostgreSQL to start.

    sudo umount /mnt/ebs-recovery
    sudo mount -o rw /dev/nvme2n1 /mnt/ebs-recovery

The restored filesystem had the same UUID as the original.
No recovery entry was added to /etc/fstab.

Do not reboot with both duplicate-UUID volumes attached.
Always verify the device serial before mounting.

## 6. Isolated Database Recovery

    docker run -d --name campus-db-recovery --network none --mount type=bind,source=/mnt/ebs-recovery/postgres,target=/var/lib/postgresql/data postgres:16

The recovery container used the existing database files
without initializing a new database.

Verification query:

    docker exec campus-db-recovery psql -U app_user -d lostfound -c "SELECT * FROM reports WHERE item_name = 'EBS Test Backpack';"

Recovered record:

| Field | Actual Result |
|---|---|
| ID | 1 |
| Item name | EBS Test Backpack |
| Description | Synthetic record for EBS persistence testing |
| Category | Bags |
| Location | Engineering Building |
| Report type | Lost |
| Image key | NULL |
| Created at | 2026-12-18 16:54:52.736835+00 |

The recovered record matched the original.

Result: PASS.

## 7. Recovery Cleanup

The temporary recovery container was stopped and removed.

The recovery filesystem was unmounted, and the temporary
volume was detached and submitted for deletion.

No errors were reported during cleanup.

The original database was restarted:

    mountpoint -q /mnt/ebs-data && docker compose -f compose.yaml -f compose.aws.yaml up -d db

PostgreSQL returned to healthy status.

The original EBS volume and snapshot were retained.

## 8. Limitations and Cost

The backup required a short database outage.

The snapshot represents database data at a specific point
in time and does not include S3 image objects.

S3 Versioning provides separate object recovery.

Snapshot storage continues to incur charges until deletion.
Retain the snapshot only for the approved demonstration
and final submission period.

## 9. Evidence

See evidence/milestone-c/storage/ for snapshot creation,
completion, recovery volume creation, mount verification
and recovered record verification.

Detailed results:
../../tests/persistence-recovery-results.md
