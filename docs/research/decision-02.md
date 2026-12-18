# Decision 02 — PostgreSQL Persistent Storage

**Project:** Campus Lost-and-Found | **Course:** CSE363

**Issue:** #9 | **Requirement:** R4

**Author:** Maryam Elhabal | **Updated:** 19 December 2026

**Status:** Final Selection — AWS Verified

## 1. Decision Question

How should a separate EBS data volume provide persistent storage for PostgreSQL?

## 2. Alternatives

- **A — EBS-backed Named Volume:** Docker local volume driver with EBS-backed bind options.
- **B — Direct EBS Bind Mount:** Direct mapping from an EBS-backed host directory to PostgreSQL.

## 3. Comparison Criteria

| Criterion | Named Volume | Direct Bind Mount |
|---|---|---|
| Persistence | Supported | Supported |
| Storage independence | Separate EBS | Separate EBS |
| Recovery | EBS snapshots | EBS snapshots |
| Configuration | Driver options | Explicit host path |
| Storage cost | Equivalent | Equivalent |
| Inspection | Volume and host | Direct mount |

## 4. Sources

[Docker Volumes](https://docs.docker.com/engine/storage/volumes/) | [Docker Bind Mounts](https://docs.docker.com/engine/storage/bind-mounts/) | [EBS Snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html)

## 5. Supporting Evidence

- **Observed:** Encrypted 10 GiB gp3 EBS volume with ext4; `/mnt/ebs-data/postgres` mapped to `/var/lib/postgresql/data`.
- **Measured:** Persistence passed container recreation and EC2 stop/start. Final redeployment preserved all four records.
- **Observed:** Snapshot recovery restored the test record on a separate recovery volume.
- **Estimated:** Equivalent costs under identical EBS settings.

Evidence: [AWS Compose](../../compose.aws.yaml), [deployment](../operations/aws-deployment.md), [EC2 restart](../operations/ec2-restart.md).

## 6. Choice and Justification

Select the direct EBS bind mount for simpler configuration, inspection, and troubleshooting. Mount verification, permissions, and Docker startup dependencies support reliable persistence.

## 7. Limitations

No comparative AWS throughput, latency, or recovery-time measurements were performed. Results establish functionality for the tested dataset, not performance superiority. Correct mounting, permissions, and consistent backups remain necessary.
