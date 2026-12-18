# EBS Configuration

## 1. Deployment Information

- Related issue: #11
- Implementation date: 2026-12-18
- Region: us-east-1
- Availability Zone: us-east-1a
- Instance ID: i-072e45bbff88917e8

## 2. Data Volume Configuration

| Parameter | Actual Configuration |
|---|---|
| Volume ID | vol-0f12d1b222c156d06 |
| Volume type | gp3 |
| Capacity | 10 GiB |
| IOPS | 3000 |
| Throughput | 125 MiB/s |
| Encryption | Enabled |
| Attachment device | /dev/sdf |
| Linux device | /dev/nvme1n1 |
| File system | ext4 |
| Label | campus-data |
| Mount point | /mnt/ebs-data |
| UUID | da39e7d6-3a10-4f0a-890e-5645b002922c |

## 3. Volume Preparation

The volume was attached to the EC2 instance in the same
Availability Zone.

The device serial was verified using lsblk.
The new volume was checked for existing filesystem signatures
before formatting.

The following commands were used to prepare the verified
empty data volume:

    sudo mkfs.ext4 -L campus-data /dev/nvme1n1
    sudo mkdir -p /mnt/ebs-data
    sudo mount /dev/nvme1n1 /mnt/ebs-data

WARNING: Formatting is destructive. Never repeat mkfs on
an existing database volume or a restored snapshot volume.

## 4. Persistent Mount Configuration

The following entry was added to /etc/fstab:

    UUID=da39e7d6-3a10-4f0a-890e-5645b002922c /mnt/ebs-data ext4 defaults,nofail 0 2

The mount configuration was verified using findmnt and
mount -a.

Automatic mounting was subsequently verified through
an actual EC2 stop/start cycle.

## 5. PostgreSQL Directory Permissions

The postgres:16 image uses PostgreSQL UID and GID 999.

    sudo mkdir -p /mnt/ebs-data/postgres
    sudo chown 999:999 /mnt/ebs-data/postgres
    sudo chmod 700 /mnt/ebs-data/postgres

Container write access was tested successfully.

## 6. Docker Mount Dependency

A systemd override was created at:

    /etc/systemd/system/docker.service.d/ebs-mount.conf

Configuration:

    [Unit]
    RequiresMountsFor=/mnt/ebs-data
    ConditionPathIsMountPoint=/mnt/ebs-data

After configuration:

    sudo systemctl daemon-reload
    sudo systemctl restart docker

Docker was verified as active with the EBS mount available.

This dependency applies to the entire Docker service.
A missing-mount negative test was not performed.
The condition checks the mount point, not its exact UUID.

## 7. Docker Compose Integration

The AWS deployment uses compose.aws.yaml to replace the
PostgreSQL named volume with a direct EBS bind mount.

Source:

    /mnt/ebs-data/postgres

Container destination:

    /var/lib/postgresql/data

The bind mount disables automatic host directory creation.

AWS startup command:

    mountpoint -q /mnt/ebs-data && docker compose -f compose.yaml -f compose.aws.yaml up -d

The local Compose configuration retains its named volume.

## 8. Storage Comparison

- Container writable layer: unsuitable for persistent database
  data because it is removed with the container.
- Docker named volume: persists independently of containers
  and is suitable for local development.
- EBS bind mount: provides explicit persistent cloud block
  storage with snapshot and recovery capabilities.
- S3: stores image objects rather than PostgreSQL data files.

## 9. Verification Results

| Test | Result |
|---|---|
| Volume attachment and encryption | PASS |
| Persistent mount configuration | PASS |
| PostgreSQL write permissions | PASS |
| EBS-backed database integration | PASS |
| Container recreation persistence | PASS |
| EC2 stop/start persistence | PASS |
| Snapshot creation | PASS |
| Recovery volume restoration | PASS |
| Recovered database record | PASS |
| Original database restart | PASS |

## 10. Evidence

See evidence/milestone-c/storage/ for EBS preparation,
mount verification, PostgreSQL integration, persistence
testing and snapshot recovery evidence.

Detailed results are documented in
../../tests/persistence-recovery-results.md.
