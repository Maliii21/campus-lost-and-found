# Decision 02 — PostgreSQL Persistent Storage

**Project:** Campus Lost-and-Found
**Course:** CSE363 — Cloud Computing
**Related Issue:** #9
**Related Requirements:** R4
**Author:** Maryam Elhabal
**Date:** 17 December 2026
**Status:** Proposed Selection — Pending AWS Verification

## 1. Decision Question

How should a separate Amazon EBS data volume be connected to PostgreSQL container storage?

## 2. Alternatives

- **A — EBS-backed Named Volume:** Configure a Docker named volume using the local volume driver with bind options pointing to an EBS-backed host directory.
- **B — Direct EBS-backed Bind Mount:** Map an EBS-backed host directory directly to the PostgreSQL container data directory.

Both alternatives satisfy the separate EBS storage requirement when correctly configured.

## 3. Criteria

| Criterion | EBS-backed Named Volume | Direct EBS Bind Mount |
|---|---|---|
| Data persistence | Supported | Supported |
| Storage independence | Separate EBS volume | Separate EBS volume |
| Backup and recovery | EBS snapshots | EBS snapshots |
| Configuration | Additional driver options | Explicit host path |
| Storage cost | Equivalent for identical EBS settings | Equivalent for identical EBS settings |
| Troubleshooting | Inspect volume options and host mount | Inspect host mount and container mapping |

## 4. Sources

- [Docker Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker Bind Mounts](https://docs.docker.com/engine/storage/bind-mounts/)
- [Amazon EBS Snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html)

## 5. Evidence

- **Observed:** The current Compose configuration uses PostgreSQL 16 with a named volume, `postgres_data`, mounted at `/var/lib/postgresql/data`.
- **Measured:** Independent local testing confirmed that both synthetic database records remained unchanged after PostgreSQL container recreation, representing 100% retention for the two-record test dataset.
- **Estimated:** Both proposed alternatives have equivalent EBS storage costs when volume capacity, type, performance settings, and snapshot usage are identical.
- **Engineering opinion:** Direct bind mounting provides a more explicit storage mapping and simplifies inspection for this project's deployment.

Evidence: [Compose configuration](../../compose.yaml), [local verification results](../../tests/milestone-b-results.md), and [initial research notes](initial-research-notes.md).

## 6. Choice and Justification

Alternative B is provisionally selected because it provides a direct mapping between the dedicated EBS-backed host directory and the PostgreSQL data directory, with fewer Docker volume configuration options.

Both alternatives can provide persistent storage. The proposed selection is based on configuration simplicity and operational transparency rather than measured performance superiority.

The final storage mapping must be confirmed with the storage and deployment owners before AWS verification.

## 7. Limitations

Local persistence testing does not establish EBS-backed persistence or snapshot recovery. The planned comparative EBS experiment has not been executed, and no comparative recovery-time measurements are available.

Correct EBS mounting, filesystem permissions, startup ordering, and database-consistent backups are required. The selection may be reconsidered if deployment or operational requirements favor Docker-managed named volumes.

Final EBS persistence and snapshot restoration tests remain pending.