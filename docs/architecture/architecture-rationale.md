# Architecture Rationale

**Project:** Campus Lost-and-Found

**Course:** CSE363 — Cloud Computing

**Milestone:** Milestone C — Final Submission

**Related Issue:** #9

**Related Requirements:** R1–R8

**Author:** Maryam Elhabal

**Date:** 17 December 2026 | **Updated:** 19 December 2026

**Status:** Final Architecture — AWS Deployment Verified

## 1. Purpose

This document explains the implemented architecture, component responsibilities, engineering decisions, design trade-offs, and limitations of the Campus Lost-and-Found system.

The architecture satisfies the required single-EC2 deployment model while supporting persistent storage, controlled network access, reproducible deployment, backup and recovery, and manageable operational costs.

## 2. Final Architecture Overview

Campus Lost-and-Found is a cloud-based web application that enables university students, faculty members, and staff to report and search for lost and found items.

The final implementation consists of a Flask application and PostgreSQL database running as separate Docker containers on a single Amazon EC2 instance. Amazon EBS provides persistent database storage, while Amazon S3 provides private image storage.

A custom VPC, public and private subnets, route tables, security group, and IAM instance profile establish the networking and access boundaries.

![Final Deployed AWS Architecture](final-architecture.png)

Editable diagram: [Final Architecture — Draw.io](final-architecture.drawio).

## 3. Compute Architecture — R1

The application uses an Infrastructure as a Service (IaaS) deployment model based on Amazon EC2.

| Parameter | Final Configuration |
|---|---|
| Instance type | t3.small |
| vCPUs | 2 |
| Memory | 2 GiB |
| Operating system | Amazon Linux 2023 |
| AWS Region | us-east-1 |
| Availability Zone | us-east-1a |
| Root volume | 8 GiB gp3 |
| Network placement | Public subnet |

The single-instance architecture reduces infrastructure complexity, compute costs, and deployment overhead.

The t3.small instance was selected over t3.micro because it provides twice the memory and baseline CPU capacity. Final deployment passed all three EC2 status checks, and monitoring recorded approximately 1.4 GiB of available system memory under the observed workload.

The selection is supported by successful deployment and documented specifications rather than comparative load testing.

Evidence: [EC2 configuration](../aws/ec2-configuration.md) and [Decision 01](../research/decision-01.md).

## 4. Network Architecture — R2

The deployment uses a custom VPC with the following configuration:

| Component | Final Configuration |
|---|---|
| VPC | 10.0.0.0/16 |
| Public subnet | 10.0.1.0/24 |
| Private subnet | 10.0.2.0/24 |
| Availability Zone | us-east-1a |
| Public route table | Local VPC route and 0.0.0.0/0 through the Internet Gateway |
| Private route table | Local VPC route only |
| Internet Gateway | Attached to the VPC |
| NAT Gateway | Not deployed |

The EC2 instance is located in the public subnet. The private subnet is deployed but unused and reserved for potential future expansion.

The security group restricts inbound TCP ports 22 and 5000 to an authorized source IP address. PostgreSQL port 5432 is not exposed publicly.

This configuration supports controlled application testing and administrative access without introducing unnecessary networking resources.

Evidence: [VPC configuration](../aws/vpc-configuration.md), [security groups](../aws/security-groups.md), and [network security results](../../tests/network-security-results.md).

## 5. Identity and Access Management — R3

The EC2 instance uses the existing AWS Academy Learner Lab instance profile, LabInstanceProfile, associated with LabRole.

The application accesses S3 through temporary role credentials obtained using the AWS SDK credential provider chain. Permanent AWS access keys are not embedded in the application or container configuration.

Allowed AWS operations were verified through practical CLI and application tests. Restricted IAM operations were documented as Learner Lab limitations.

The complete permissions of the provided role could not be independently inspected. Therefore, strict least-privilege enforcement cannot be fully established.

## 6. Persistent Database Storage — R4

PostgreSQL 16 stores its data on a separate encrypted 10 GiB gp3 EBS volume in us-east-1a.

The volume uses an ext4 filesystem mounted at `/mnt/ebs-data`. The PostgreSQL directory is directly bind-mounted into the database container.

| Component | Configuration |
|---|---|
| Data volume | 10 GiB gp3 |
| Encryption | Enabled |
| Host directory | `/mnt/ebs-data/postgres` |
| Container directory | `/var/lib/postgresql/data` |
| Automatic mounting | UUID-based `/etc/fstab` entry |
| Startup protection | Docker systemd mount dependency and mount-point condition |

The direct bind mount was selected for configuration simplicity and operational transparency.

Persistence was verified after container recreation, EC2 stop/start, and application redeployment. Final independent redeployment preserved all four existing database records.

A database-consistent EBS snapshot was created after gracefully stopping PostgreSQL. Recovery was verified using a separate snapshot-based volume and an isolated PostgreSQL container. The temporary recovery volume was removed, while the completed snapshot was retained.

Evidence: [Decision 02](../research/decision-02.md), [AWS Compose configuration](../../compose.aws.yaml), and [EC2 restart verification](../operations/ec2-restart.md).

## 7. Object Storage — R5

Amazon S3 stores lost and found item images independently of the application container and relational database.

The bucket uses:

- Block Public Access.
- Enabled object versioning.
- SSE-S3 server-side encryption.
- Unique object keys under the `reports/` prefix.
- Presigned image URLs with a configured validity period of 300 seconds.

PostgreSQL stores report metadata and the associated S3 object key rather than storing image binary data.

The Flask application uploads images through Boto3 using the EC2 instance role. During search, the application generates presigned URLs for controlled browser retrieval.

Image upload, database object-key storage, image retrieval, object versioning, and denial of anonymous object access were verified.

This separation keeps image storage independent of container recreation and reduces the need to store binary image data in PostgreSQL.

## 8. Containerization — R6

Docker Compose manages two application services:

| Service | Configuration |
|---|---|
| Application | Flask, Gunicorn, Python 3.13 slim |
| Database | PostgreSQL 16 |
| Application port | TCP 5000 |
| Database port | TCP 5432 — internal only |
| Application user | Non-root UID 10001 |
| Restart policy | unless-stopped |
| Networking | Internal Docker Compose network |

The application communicates with PostgreSQL using the Compose service name rather than a hard-coded container IP address.

The optimized Python slim image was selected following a controlled local experiment.

| Image | Measured Size |
|---|---:|
| Standard Python 3.13 | 1,575.8 MiB |
| Python 3.13 slim | 193.4 MiB |
| Reduction | 87.7% |

Final AWS deployment and redeployment verified container health, application routes, database connectivity, persistent storage, and S3 integration.

Evidence: [Decision 03](../research/decision-03.md), [experiment results](../research/experiment-results.md), and [AWS deployment](../operations/aws-deployment.md).

## 9. Automation and Operations — R7

Reusable AWS CLI and Bash scripts support infrastructure provisioning, server bootstrap, and infrastructure inspection.

The inspection script retrieves EC2, VPC, subnet, security group, EBS, snapshot, and S3 configuration information.

Script execution was verified using temporary Learner Lab credentials. Independent execution was performed from a separate project workspace on the same workstation.

Deployment documentation records prerequisites, configuration steps, verification commands, and troubleshooting procedures.

## 10. Monitoring and Cost Management — R8

CloudWatch EC2 metrics and host-level commands were used to inspect CPU utilization, network activity, memory availability, disk usage, and container resource consumption.

A controlled application-container interruption demonstrated failure diagnosis and manual service recovery without stopping PostgreSQL or deleting persistent data.

The estimated monthly infrastructure cost is approximately $6.32 under the documented operating assumptions. This estimate includes compute, EBS storage, snapshots, S3 usage, networking, and public IPv4 charges.

The estimate is not an actual AWS invoice and may vary with operating hours, resource usage, and pricing.

Evidence: [final cost analysis](../cost/final-cost-analysis.md).

## 11. Application Data Flow

### 11.1. Reporting Workflow

1. An authorized client accesses the Flask application through TCP port 5000.
2. The user submits a lost or found item report with an optional image.
3. Flask validates the submitted fields and image constraints.
4. If an image is provided, the application uploads it to the private S3 bucket.
5. PostgreSQL stores the report metadata and optional S3 object key.
6. Database records are persisted on the dedicated EBS volume.

### 11.2. Search Workflow

1. The user submits optional search filters.
2. Flask executes a parameterized PostgreSQL query through the internal Docker network.
3. PostgreSQL returns matching report records.
4. Flask generates presigned URLs for associated S3 images.
5. The browser displays the matching reports and retrieves images using the signed URLs.

### 11.3. Backup and Recovery Workflow

1. PostgreSQL is gracefully stopped to support database consistency.
2. An EBS snapshot is created and verified.
3. A separate recovery volume is created from the completed snapshot.
4. An isolated PostgreSQL container verifies the recovered record.
5. Temporary recovery resources are removed.

## 12. Engineering Decisions and Trade-offs

| Decision | Selected Alternative | Main Trade-off |
|---|---|---|
| EC2 instance type | t3.small | Higher compute cost for greater resource headroom |
| PostgreSQL storage | Direct EBS bind mount | Explicit storage mapping requires correct host mounting |
| Docker base image | Python 3.13 slim | Smaller image with fewer preinstalled system packages |

These decisions are supported by documented alternatives, technical criteria, reliable sources, observed deployment results, and measured evidence where available.

## 13. Architecture Limitations

- The single EC2 instance remains a single point of failure.
- Flask and PostgreSQL share host computing resources.
- The architecture does not provide automatic failover or independent host-level scaling.
- Public IPv4 addresses may change after EC2 stop/start.
- Application access uses restricted HTTP rather than production HTTPS.
- The Learner Lab instance profile limits custom IAM configuration and complete permission inspection.
- Unauthorized-source SSH access restrictions were successfully verified on 2026-12-19 using two different Internet networks. Authorized TCP port 22 access succeeded before and after the blocked unauthorized connection attempt.
- Comparative EC2 load testing and EBS performance benchmarking were not performed.
- The controlled Docker experiment measures image size rather than production performance.
- Snapshot recovery was verified manually; automated backup scheduling is not implemented.

## 14. Future Improvements

Potential improvements for a production deployment include:

- HTTPS with a trusted TLS certificate.
- Application authentication and authorization.
- Automated database backup scheduling and recovery monitoring.
- More granular IAM permissions in an unrestricted AWS environment.
- Independent application and database scaling.
- Multi-AZ deployment and high-availability mechanisms.

These improvements are not part of the deployed course architecture and would require additional resources, configuration, and appropriate authorization.

## 15. Conclusion

The final Campus Lost-and-Found architecture provides a functional single-EC2 cloud deployment with separate application and database containers, persistent EBS storage, private S3 image storage, controlled network access, and verified backup and recovery.

The selected engineering decisions balance implementation simplicity, resource availability, operational cost, and the course requirements.

The architecture is suitable for the tested academic workload. Its documented limitations distinguish verified functionality from production-level availability, scalability, and security capabilities.
