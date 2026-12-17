# Initial Engineering Research Notes

## 1. Research Overview

- **Project:** Campus Lost-and-Found
- **Course:** CSE363 — Cloud Computing
- **Milestone:** B — Technical Checkpoint
- **Related Issue:** #3 — Application Design & Reporting Workflow
- **Prepared by:** Maryam Elhabal
- **Date:** 12 December 2026
- **Research Status:** Preliminary Research

The purpose of this document is to identify engineering decisions, evaluate feasible alternatives, establish comparison criteria, collect reliable technical references, and plan a repeatable experiment.

The proposed selections are based on the current project architecture, functional requirements, budget constraints, and technical documentation.

The comparisons presented in this document are preliminary qualitative assessments rather than measured experimental results.

## 2. Decision 01 — EC2 Deployment Architecture

### 2.1. Research Question

Should the Flask application and PostgreSQL database run on a single EC2 instance or separate EC2 instances?

### 2.2. Alternatives

- **Alternative A:** A single EC2 instance hosting Flask and PostgreSQL in separate Docker containers.
- **Alternative B:** Separate EC2 instances for the application and database.

### 2.3. Comparison Criteria

| Criterion | Single EC2 | Separate EC2 Instances |
|---|---|---|
| Infrastructure cost | Lower expected cost | Higher expected cost |
| Deployment complexity | Lower | Higher |
| Security isolation | Container and network isolation | Instance and network isolation |
| Resource utilization | Shared CPU and memory | Separate instance resources |
| Scalability | Limited independent scaling | Independent scaling |
| Failure isolation | Shared instance failure risk | Better workload isolation |

### 2.4. Proposed Selection

Alternative A — Single EC2 instance.

### 2.5. Initial Rationale

A single EC2 instance is appropriate for the expected application workload and limited project budget.

Flask and PostgreSQL will run in separate containers. PostgreSQL will communicate with Flask through the internal Docker network without exposing its database port publicly.

The main limitations are shared computing resources and a single instance failure domain.

### 2.6. Supporting References

- R01 — Amazon EC2 On-Demand Pricing.
- R02 — Amazon EC2 Security Groups.

### 2.7. Evidence Status

Preliminary qualitative assessment and existing infrastructure cost estimates. No comparative performance measurements have been performed.

## 3. Decision 02 — PostgreSQL Persistent Storage

### 3.1. Research Question

How should a separate Amazon EBS volume be connected to PostgreSQL container storage?

### 3.2. Alternatives

- **Alternative A:** Docker-managed named volume configured using the local volume driver with a bind mount to a dedicated EBS-backed host directory.
- **Alternative B:** Direct Docker bind mount to a dedicated EBS-backed host directory.

Both alternatives use a separate EBS data volume and satisfy the project's persistent storage requirement when correctly configured.

### 3.3. Comparison Criteria

| Criterion | EBS-backed Named Volume | Direct EBS-backed Bind Mount |
|---|---|---|
| Container recreation persistence | Supported | Supported |
| Storage independence | Separate EBS volume | Separate EBS volume |
| Backup and recovery | EBS snapshots supported | EBS snapshots supported |
| Configuration complexity | Additional volume driver configuration | Direct host path configuration |
| Storage cost | Equivalent for identical EBS settings | Equivalent for identical EBS settings |
| Storage management | Named Docker volume with explicit backing path | Explicit host directory mapping |
| Troubleshooting | Requires inspecting volume configuration and host mount | Direct inspection of host mount and container mapping |

### 3.4. Proposed Selection

Alternative B — Direct EBS-backed bind mount.

### 3.5. Initial Rationale

Both alternatives provide persistent PostgreSQL storage using a separate EBS volume.

A direct bind mount is proposed because it provides an explicit mapping between the mounted EBS directory and the PostgreSQL container data directory.

This approach simplifies storage configuration, inspection, and documentation for the current project.

Both alternatives require correct EBS mounting, filesystem permissions, database-consistent backups, and verification of data persistence.

### 3.6. Supporting References

- R03 — Docker Volumes.
- R04 — Docker Bind Mounts.
- R05 — Amazon EBS Snapshots.

### 3.7. Evidence Status

Preliminary qualitative assessment supported by technical documentation.

A comparative persistence and recovery experiment is planned in Section 5.

## 4. Decision 03 — S3 Image Access Strategy

### 4.1. Research Question

How should the application provide controlled access to item images stored in a private Amazon S3 bucket?

### 4.2. Alternatives

- **Alternative A:** Application-proxied image retrieval, where Flask retrieves images from S3 using authorized AWS credentials and returns them to the client.
- **Alternative B:** S3 presigned URLs, where Flask generates temporary authorized URLs that allow clients to retrieve images directly from S3.

Both alternatives use a private S3 bucket with Block Public Access enabled and versioning configured.

### 4.3. Comparison Criteria

| Criterion | Application-proxied Retrieval | S3 Presigned URLs |
|---|---|---|
| Bucket privacy | Private | Private |
| Access control | Application-controlled access for each request | Time-limited signed URLs |
| Application workload | Higher due to image retrieval and delivery | Lower because clients retrieve images directly from S3 |
| Network traffic | Image data passes through Flask | Image data is transferred directly from S3 to the client |
| Scalability | Limited by application resources | Reduced dependency on application resources |
| Cost | Potential additional EC2 resource and network usage | S3 request and data transfer charges apply |
| Integration complexity | Requires an image retrieval endpoint | Requires URL generation and expiration management |
| Access revocation | Application can reject subsequent requests | Issued URLs generally remain usable until expiration unless access is otherwise restricted |

### 4.4. Proposed Selection

Alternative B — S3 presigned URLs.

### 4.5. Initial Rationale

Presigned URLs allow clients to retrieve images directly from Amazon S3 without making the bucket public.

This approach reduces the image delivery workload on the Flask application and avoids routing image data through the EC2 instance.

PostgreSQL will store report metadata and the corresponding S3 object key rather than the image file or the temporary presigned URL.

The Flask application will generate presigned URLs using authorized AWS credentials when image access is required.

The proposed S3 configuration includes:

- Private S3 bucket.
- Block Public Access enabled.
- Object versioning enabled.
- Role-based application access.
- Temporary presigned URLs with a configurable expiration period.

The main limitations include URL expiration, dependency on valid AWS credentials, and the possibility of URL sharing before expiration.

### 4.6. Supporting References

- R06 — Amazon S3 Block Public Access.
- R07 — Boto3 Presigned URLs.

### 4.7. Evidence Status

Preliminary qualitative assessment supported by technical documentation.

Actual S3 integration, authorized image retrieval, and access-control testing remain pending.

No comparative performance or cost measurements have been performed.

## 5. Planned Experiment

### 5.1. Experiment Definition

| Property | Description |
|---|---|
| Experiment ID | EXP-01 |
| Experiment Title | PostgreSQL Persistence and Container Recreation |
| Related Decision | Decision 02 |
| Objective | Compare data persistence and database recovery time after container recreation |
| Alternative A | EBS-backed Docker named volume using the local volume driver with bind options |
| Alternative B | Direct EBS-backed bind mount |
| Environment | AWS EC2 with Docker Compose |
| Dataset | 100 synthetic reports |
| Number of Trials | Three trials per alternative |
| Status | Planned — Not Executed |

### 5.2. Research Question

Can both EBS-backed storage configurations preserve PostgreSQL records after container recreation, and how do their database recovery times compare?

### 5.3. Controlled Variables

- Same EC2 instance and instance configuration.
- Same PostgreSQL image version.
- Same database schema.
- Same synthetic dataset.
- Same EBS volume type, capacity, and performance settings.
- Same filesystem and mount options.
- Separate test directories on the same EBS volume.
- Same Docker configuration except for the storage mapping.
- Same container recreation and database readiness verification procedures.
- Only one storage alternative running at a time.

### 5.4. Experiment Procedure

1. Verify that the dedicated EBS volume is correctly mounted.
2. Configure PostgreSQL using the selected storage alternative in an isolated test directory.
3. Initialize the database and insert 100 synthetic reports.
4. Verify the initial record count and save a reference copy of the record contents.
5. Start timing immediately before initiating PostgreSQL container recreation.
6. Recreate the PostgreSQL container without deleting its persistent storage.
7. Stop timing when PostgreSQL successfully executes a predefined SQL readiness query.
8. Verify the recovered record count and compare record contents with the reference dataset.
9. Restore the same initial test conditions before each subsequent trial.
10. Repeat the experiment three times for each storage alternative.
11. Calculate data retention percentages and average recovery times.
12. Compare the measured results and document any limitations.

### 5.5. Measurement Metrics

| Metric | Unit |
|---|---|
| Initial record count | Records |
| Recovered record count | Records |
| Data retention | Percentage |
| Record content verification | Pass / Fail |
| Database recovery time | Seconds |
| Average recovery time | Seconds |

Data retention percentage:

Data Retention (%) = (Recovered Records / Initial Records) × 100

Average recovery time:

Average Recovery Time = Sum of Recovery Times / Number of Trials

### 5.6. Planned Results Table

| Storage Alternative | Trial | Initial Records | Recovered Records | Retention (%) | Content Verification | Recovery Time (s) |
|---|---:|---:|---:|---:|---|---:|
| EBS-backed Named Volume | 1 | 100 | — | — | — | — |
| EBS-backed Named Volume | 2 | 100 | — | — | — | — |
| EBS-backed Named Volume | 3 | 100 | — | — | — | — |
| Direct EBS Bind Mount | 1 | 100 | — | — | — | — |
| Direct EBS Bind Mount | 2 | 100 | — | — | — | — |
| Direct EBS Bind Mount | 3 | 100 | — | — | — | — |

### 5.7. Expected Results

Both storage alternatives are expected to preserve all records after container recreation when the EBS volume is correctly mounted and persistent storage is retained.

Because both alternatives use the same underlying EBS storage, substantial differences in recovery time are not necessarily expected.

No assumption is made about which alternative will achieve a shorter recovery time.

These expectations are not measured results.

### 5.8. Limitations and Safety Considerations

- The experiment has not yet been executed.
- Docker Compose and EBS configuration must be available before execution.
- Only synthetic data will be used.
- Both alternatives must use verified EBS-backed storage.
- Persistent storage must not be deleted during container recreation.
- Existing project data must not be modified or removed.
- AWS resource usage must remain within the approved project budget.
- Operating system caching and background resource utilization may influence recovery times.
- Three trials per alternative provide a limited preliminary comparison.
- Both alternatives ultimately use bind-mounted EBS-backed directories, so measured differences may be negligible.
- Container recreation does not demonstrate recovery from EBS volume loss or EC2 instance failure.
- EBS snapshot restoration requires separate verification.

## 6. Team Coordination

### 6.1. Proposed Research Responsibilities

| Team Member | Proposed Responsibility |
|---|---|
| Maryam Elhabal | Design the experiment, define comparison criteria, analyze results, and document engineering decisions. |
| Catherine Adel | Provide EC2 configuration and infrastructure details. |
| Mohamed Ibrahim | Configure Docker storage alternatives and assist with container recreation and recovery measurements. |
| Omar Ali | Configure EBS-backed storage and provide S3 configuration details. |
| Andrew Gamal | Provide infrastructure cost estimates for the alternatives. |
| Mahmoud Ahmed | Assist with record verification and test evidence documentation. |

### 6.2. Measurement Coordination

The planned persistence experiment requires coordination primarily with Mohamed Ibrahim and Omar Ali.

Docker Compose storage configurations, the EBS mount path, and the database recreation procedure must be agreed upon before execution.

### 6.3. Coordination Status

Pending team confirmation.

The responsibilities described above represent proposed collaborative work and must not be recorded as completed individual contributions until the corresponding work has been performed.

## 7. Technical References

All references are official technical documentation or official service pricing information.

Access date: 12 December 2026.

| ID | Reference | URL |
|---|---|---|
| R01 | AWS — Amazon EC2 On-Demand Pricing | https://aws.amazon.com/ec2/pricing/on-demand/ |
| R02 | AWS — Amazon EC2 Security Groups | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html |
| R03 | Docker Documentation — Volumes | https://docs.docker.com/engine/storage/volumes/ |
| R04 | Docker Documentation — Bind Mounts | https://docs.docker.com/engine/storage/bind-mounts/ |
| R05 | AWS — Amazon EBS Snapshots | https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html |
| R06 | AWS — Blocking Public Access to Amazon S3 Storage | https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html |
| R07 | AWS Boto3 Documentation — Presigned URLs | https://docs.aws.amazon.com/boto3/latest/guide/s3-presigned-urls.html |

## 8. Conclusion

Three engineering decisions have been identified, with feasible alternatives, comparison criteria, proposed selections, and supporting technical references.

A repeatable experiment has been planned to evaluate PostgreSQL persistence and recovery time after container recreation.

The proposed engineering selections remain subject to final integration, measurement, and evidence-based evaluation.

Final research analysis and experimental results will be documented as part of Issue #9 — Research, Final Architecture & Integration.

## 9. Milestone C Research Update

**Date:** 17 December 2026

**Related Issue:** #9 — Research, Final Architecture & Integration

The preliminary research documented above has been developed into the following engineering decision records:

- [Decision 01 — EC2 Instance Type Selection](decision-01.md)
- [Decision 02 — PostgreSQL Persistent Storage](decision-02.md)
- [Decision 03 — Docker Base Image Selection](decision-03.md)

The preliminary single-EC2 versus separate-instance comparison is retained as architectural background. The formal EC2 engineering decision has been refined to compare t3.micro and t3.small, allowing both alternatives to preserve the required single-EC2 architecture.

The Docker base image comparison performed by Mohamed Ibrahim has been selected as the measured engineering experiment for the final research deliverables.

The experiment demonstrated an 87.7% reduction in application image size when using `python:3.13-slim` instead of `python:3.13`.

The analysis and supporting evidence are documented in:

- [Engineering Experiment Results](experiment-results.md)
- [Original Docker Optimization Documentation](docker-optimization.md)

The comparative EBS experiment described in Section 5 remains unexecuted and is no longer required for the selected research measurement.

Mandatory EBS persistence and snapshot restoration tests remain required.

The preliminary S3 image access research in Section 4 will support the final architecture rationale and application integration.

Decision 02 remains provisional until the final EBS storage configuration is confirmed.

The original preliminary research is retained to preserve the engineering decision-making history.