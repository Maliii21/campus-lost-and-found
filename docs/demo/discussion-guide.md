# Campus Lost and Found — Discussion Guide

## 1. Project Overview

### Problem Statement

University students may lose personal belongings around campus. Traditional reporting methods are inefficient and make it difficult to match lost items with found items.

### Proposed Solution

A cloud-based Campus Lost and Found application that allows users to submit lost and found reports and retrieve existing reports through searching and filtering.

### Main Workflows

- Report a lost or found item.
- Upload an optional item image.
- Search and filter existing reports.
- Retrieve report metadata and images.

### Technology Stack

| Technology | Purpose |
|---|---|
| HTML, CSS and JavaScript | User interface |
| Flask | Backend application |
| Gunicorn | Application server |
| PostgreSQL | Structured report metadata |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| EC2 | Cloud compute |
| VPC | Network isolation |
| Security Groups | Network access control |
| IAM | AWS authentication and authorization |
| EBS | Persistent database storage |
| S3 | Object and image storage |
| AWS CLI | Infrastructure operations |
| CloudWatch | Monitoring |
| GitHub | Version control and collaboration |

## 2. System Architecture

The application is deployed on an EC2 instance inside a public subnet within a custom VPC.

Docker Compose manages two cooperating containers:

- Flask application container.
- PostgreSQL database container.

PostgreSQL stores structured report metadata on an EBS-backed directory.

S3 stores uploaded images in a private bucket.

The application accesses S3 through temporary credentials provided by the EC2 IAM role.

### Report Submission Data Flow

1. The user submits a report through the browser.
2. The request reaches EC2 through the permitted application port.
3. Flask validates the submitted information.
4. If an image is provided, Flask uploads it to S3.
5. Report metadata and the image object key are stored in PostgreSQL.
6. The application returns a response to the user.

If database insertion fails after image upload, the application attempts to remove the uploaded image version.

### Search and Retrieval Data Flow

1. The user submits search criteria.
2. Flask queries PostgreSQL using parameterized SQL.
3. PostgreSQL returns matching records.
4. Flask generates temporary presigned URLs for stored images.
5. The browser retrieves the images directly from S3.

## 3. Application and Database Design

### Why Flask?

Flask is a lightweight Python web framework suitable for a small application with straightforward reporting and search workflows.

### Why PostgreSQL?

Report metadata is structured and benefits from relational constraints, transactions, and SQL queries.

### Reports Table

| Field | Purpose |
|---|---|
| id | Unique report identifier |
| item_name | Item name |
| description | Item details |
| category | Item classification |
| location | Lost or found location |
| report_type | Lost or Found |
| image_key | S3 object reference |
| created_at | Report creation timestamp |

### Why Store Image Keys Instead of Images?

PostgreSQL stores metadata and the S3 object key, while S3 stores the actual image.

This separates structured data from object storage and avoids unnecessarily increasing the database size.

### Why Parameterized SQL?

Parameterized queries separate user input from SQL instructions and reduce SQL injection risks.

## 4. Docker and Container Cooperation

### What Is Docker?

Docker packages an application and its dependencies into a reproducible container environment.

### Image vs Container

An image is the packaged application template.

A container is a running or stopped instance of that image.

### What Is a Dockerfile?

A Dockerfile defines the instructions used to build a Docker image.

### What Is Docker Compose?

Docker Compose defines and manages multiple cooperating services using a YAML configuration file.

Our project uses an application service and a database service.

### Why Two Containers?

Separating the application and database allows independent management, clearer responsibilities, and isolated service lifecycles.

### How Do the Containers Communicate?

The application connects to PostgreSQL using the Compose service name `db` over the internal Docker network.

PostgreSQL uses port 5432 internally without publishing that port to the public Internet.

### What Is a Health Check?

A health check verifies whether a service is functioning correctly rather than merely checking whether its process exists.

### Why Run the Application as Non-Root?

Running as a non-root user reduces the privileges available to the application process.

### Why Gunicorn?

Gunicorn provides a WSGI application server suitable for deploying Flask without relying on its development server.

### Why Does Data Survive Container Recreation?

PostgreSQL data is stored outside the container's writable layer using an EBS-backed bind mount.

Replacing the container does not remove the mounted database files.

## 5. EC2 and Networking

### What Is EC2?

Amazon EC2 provides virtual servers for running applications.

Our application and database containers run on a t3.small EC2 instance.

### What Is a VPC?

A Virtual Private Cloud is a logically isolated network in AWS.

Our VPC uses the CIDR range 10.0.0.0/16.

### Public and Private Subnets

| Public Subnet | Private Subnet |
|---|---|
| 10.0.1.0/24 | 10.0.2.0/24 |
| Has a route to the Internet Gateway | No direct Internet Gateway route |
| Hosts the project EC2 instance | Configured but unused by application resources |

The database is isolated through Docker networking, not through a separate EC2 instance in the private subnet.

### What Is an Internet Gateway?

An Internet Gateway enables Internet connectivity for appropriately configured VPC resources.

### What Is a Route Table?

A route table determines where network traffic is directed.

### What Is a Security Group?

A security group is a stateful virtual firewall controlling traffic to and from associated resources.

### Project Ports

| Port | Purpose | Access |
|---|---|---|
| 22 | SSH | Authorized client IP only |
| 5000 | Web application | Authorized client IP only |
| 5432 | PostgreSQL | Internal Docker network |

### Why Use /32?

An IPv4 /32 rule identifies one specific IP address.

This restricts access to the authorized public client IP.

### Why Does the Website Sometimes Stop Opening?

The client public IP may change while the security group still permits the previous IP.

The EC2 public IP may also change after stopping and starting the instance.

These are connectivity issues and do not necessarily indicate application or deployment failure.

## 6. IAM

### What Is IAM?

Identity and Access Management controls authentication and authorization for AWS resources.

### IAM User vs IAM Role

An IAM user represents an identity that may have long-term credentials.

An IAM role is assumed by an authorized entity and provides temporary credentials.

### Why Use LabRole?

AWS Academy provides LabRole for permitted AWS operations.

The EC2 instance uses an instance profile associated with this role.

### How Does the Application Access S3?

Boto3 obtains temporary credentials through the EC2 instance role.

AWS access keys are not hardcoded in the application.

### What Is Least Privilege?

Least privilege means granting only the permissions required to perform a task.

The Learner Lab restricts policy inspection and modification, so complete least-privilege verification was not possible.

Allowed and denied actions were tested within the available permissions.

## 7. EBS and Persistence

### What Is EBS?

Elastic Block Store provides persistent block storage for EC2 instances.

### Why Use EBS for PostgreSQL?

PostgreSQL requires persistent filesystem storage.

EBS provides storage that is independent of the container lifecycle.

### Project EBS Configuration

- Volume type: gp3.
- Data volume size: 10 GiB.
- Filesystem: ext4.
- Encryption: enabled.
- Mount point: `/mnt/ebs-data`.
- Database directory: `/mnt/ebs-data/postgres`.

### What Is a Bind Mount?

A bind mount maps a specific host directory into a container.

The PostgreSQL data directory is mapped to the EBS-backed host directory.

### Why Configure fstab?

The filesystem table allows the EBS filesystem to be mounted automatically during server startup.

### Why Add a Docker Mount Dependency?

The Docker service is configured to require the EBS mount before starting.

This reduces the risk of starting PostgreSQL against an unintended host directory when persistent storage is unavailable.

The missing-mount negative scenario was not fully tested.

### What Is an EBS Snapshot?

An EBS snapshot is a point-in-time backup of an EBS volume.

### How Was Recovery Verified?

The database was gracefully stopped before snapshot creation.

A new recovery volume was created from the snapshot, attached, and mounted separately.

An isolated PostgreSQL container was started using the recovered files.

Existing database records were successfully retrieved.

The temporary recovery resources were removed without modifying the original data volume.

## 8. S3 Object Storage

### What Is S3?

Amazon S3 provides object storage for files and other unstructured data.

### Why Use S3 for Images?

S3 separates image storage from the application server and database.

Images can be managed independently of the EC2 and container lifecycles.

### What Is S3 Versioning?

Versioning preserves multiple versions of an object and allows previous versions to be retrieved.

### What Is a Presigned URL?

A presigned URL provides temporary authorized access to a private S3 object.

Our application generates image URLs with a configured expiration of 300 seconds.

### Why Keep the Bucket Private?

Private storage prevents unrestricted anonymous access.

The application provides temporary access only when an image needs to be retrieved.

### What Is SSE-S3?

Server-side encryption with S3-managed keys protects stored objects at rest.

### EBS vs S3

| EBS | S3 |
|---|---|
| Block storage | Object storage |
| Mounted filesystem | API-based access |
| PostgreSQL data | Uploaded images |
| Volume snapshots | Object versioning |

## 9. Automation and Monitoring

### What Is AWS CLI?

AWS CLI allows AWS services to be accessed through terminal commands.

### Why Use an Automation Script?

Automation improves reproducibility, reduces repeated manual work, and makes infrastructure inspection more consistent.

The project inspection script collects EC2, networking, EBS, snapshot, and S3 information without modifying resources.

### What Is CloudWatch?

CloudWatch collects AWS monitoring metrics.

The project examined CPU utilization and network traffic.

### Why Use Docker Stats?

Docker Stats provides container-level CPU and memory usage information.

### Monitoring Limitation

The collected measurements represent observed resource usage.

They do not establish maximum application capacity or comparative load-testing performance.

## 10. Operational Failure and Recovery

### What Failure Was Tested?

A controlled manual stop of the application container.

### How Was It Diagnosed?

Container status, application logs, and HTTP connectivity were inspected.

### How Was It Recovered?

The application container was manually started and its health and HTTP responses were verified.

### Why Was the Database Still Available?

The application and database run as separate services.

Stopping the application container does not automatically stop PostgreSQL.

### What Is the Restart Policy?

The configured `unless-stopped` policy allows containers to restart under applicable conditions.

A deliberate manual stop suppresses automatic restart until the service is started again.

The performed failure test demonstrated manual operational recovery, not automatic recovery from an unexpected crash.

## 11. Research and Engineering Decisions

### Decision 01 — EC2 Instance Selection

| Criteria | t3.micro | t3.small |
|---|---|---|
| vCPU | 2 | 2 |
| RAM | 1 GiB | 2 GiB |
| Relative compute cost | Lower | Higher |
| Memory headroom | Lower | Higher |

Selected: t3.small.

Reason: Additional memory headroom for the application and database containers.

Limitation: No comparative workload benchmark was performed between the two instance types.

### Decision 02 — Persistent Storage

Alternatives:

- EBS-backed Docker named volume.
- EBS direct bind mount.

Selected: EBS direct bind mount.

Reason: Explicit storage location, easier inspection, and clearer recovery procedures.

Limitation: No comparative EBS performance benchmark was performed.

### Decision 03 — Docker Image Optimization

| Image | Measured Size |
|---|---|
| Standard Python image | 1,575.8 MiB |
| Python slim image | 193.4 MiB |

Measured reduction: approximately 87.7%.

Selected: Python slim.

Reason: Reduced image size and unnecessary operating system packages.

The optimized application was verified through functional tests and AWS deployment.

The experiment measured image size, not comparative network transfer time or runtime memory consumption.

## 12. Cost Analysis and Cleanup

The estimated project cost was approximately $6.32 under the documented usage assumptions.

Main cost components:

- EC2 compute.
- EBS volumes.
- EBS snapshots.
- S3 storage and requests.
- Data transfer.
- Public IPv4 address charges.

### Does Stopping EC2 Remove All Costs?

No.

Compute charges may stop, but retained EBS volumes, snapshots, S3 objects, and other billable resources may continue to generate costs.

### Why Is Cleanup Important?

Cleanup removes unnecessary resources and prevents avoidable charges.

Actual cleanup is deferred until the final discussion and submission are complete.

## 13. Mandatory Verification Tests

| Test | Purpose |
|---|---|
| T1 | Verify deployed application reachability |
| T2 | Verify container cooperation |
| T3 | Verify persistent database storage |
| T4 | Verify S3 storage protection |
| T5 | Verify backup and recovery |
| T6 | Verify network security and IAM |
| T7 | Verify automation |
| T8 | Verify operational failure recovery |

All eight mandatory tests have documented PASS results under the tested conditions.

Additional verification:

- APP-06: S3 cleanup following controlled database insertion failure.
- NET-03: Unauthorized SSH access restriction.

## 14. Troubleshooting Questions

### Q1. The website is not opening. What do you check?

EC2 state, public IP, client public IP, security group, application port, Docker service, container health, and application logs.

### Q2. SSH is not connecting. What do you check?

EC2 public IP, authorized client IP, port 22 inbound rule, network connectivity, and SSH key configuration.

### Q3. PostgreSQL is unavailable. What do you check?

Database container status, logs, readiness, internal networking, and EBS mount.

### Q4. Database records disappear after recreation. What do you check?

The EBS mount, database bind mount, data directory, and Compose project configuration.

Do not format the volume or delete database files.

### Q5. Images are not displayed. What do you check?

The stored image key, S3 object existence, IAM permissions, bucket configuration, and presigned URL validity.

### Q6. Why is port 5432 blocked externally?

The database is intended for internal application communication and should not be exposed directly to the Internet.

### Q7. Why use both EBS and S3?

They serve different storage requirements: persistent database files and independent image objects.

### Q8. Why not store AWS access keys in the application?

Hardcoded credentials introduce security risks. The EC2 role supplies temporary credentials.

### Q9. Why does the application need Docker Compose?

Compose defines both services, their networking, configuration, and storage mappings consistently.

### Q10. What happens if EC2 stops?

The application becomes unavailable while the instance is stopped. EBS and S3 data remain available subject to resource retention.

After starting the instance, verify the mount, Docker service, containers, and current public IP.

### Q11. What happens if an S3 upload succeeds but database insertion fails?

The application attempts to remove the uploaded image version to avoid leaving an orphaned object.

This behavior was verified through APP-06 using a controlled insertion failure.

### Q12. Is the application publicly accessible to everyone?

No. The deployed security group restricts access to authorized client IP addresses.

### Q13. Does the private subnet host the database?

No. PostgreSQL runs on the same EC2 instance as the application but communicates through the internal Docker network.

### Q14. Did you achieve complete least-privilege IAM configuration?

Full policy verification was restricted by AWS Academy permissions. The available allowed and denied actions were tested and the limitation was documented.

### Q15. Is the project production-ready?

It is a functional educational cloud deployment.

Production improvements could include HTTPS, authentication, managed database services, high availability, and more comprehensive monitoring and testing.

## 15. Individual Contributions

| Member | Main Responsibility |
|---|---|
| Maryam Elhabal | Application design, architecture, research, engineering decisions, and integration verification |
| Catherine Adel | EC2, VPC, and network security |
| Omar Ali | IAM, EBS, S3, backup and recovery |
| Mohamed Ibrahim | Docker, Compose, optimization, and deployment |
| Andrew Gamal | AWS CLI, automation, monitoring, cost, and cleanup |
| Mahmoud Ahmed | Search workflow, testing, and final documentation |

Each member should review their actual commits, pull requests, and contribution records.

## 16. Individual Discussion Checklist

- Explain your own technical contribution.
- Explain the complete system architecture.
- Demonstrate your assigned implementation.
- Understand the purpose of each demonstration command.
- Explain at least one engineering decision.
- Support the decision with a source or measurement.
- Diagnose a hypothetical technical failure.
- Answer questions outside your assigned area.
- Identify the relevant contribution log entries and GitHub pull requests.
- Explain documented project limitations honestly.