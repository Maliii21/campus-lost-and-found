# Preliminary AWS Cost Estimation & Budget Planning

## 1. Project Information

| Field | Details |
|---|---|
| Project | Campus Lost-and-Found |
| Course | CSE363 — Cloud Computing |
| Milestone | Milestone A |
| Related Issue | #2 |
| Primary Owner | Maryam Elhabal |
| Supporting Member | Andrew Gamal |
| Estimation Date | December 11, 2026 |
| AWS Region | US East (N. Virginia) — us-east-1 |
| Pricing Model | On-Demand |
| Target Monthly Budget | $5–$7 USD |
| Estimation Tool | AWS Pricing Calculator |
| Environment | AWS Academy Learner Lab |

## 2. Objective

The objective of this document is to estimate the expected AWS infrastructure and operational costs of the Campus Lost-and-Found system before deployment.

The estimation supports resource selection, budget planning, cost optimization, and identification of potential unexpected charges while considering AWS Academy Learner Lab restrictions.

All costs presented in this document are preliminary estimates rather than actual billing records.

## 3. Infrastructure Scope

The proposed infrastructure includes:

- One Linux Amazon EC2 instance.
- A custom Amazon VPC.
- One public subnet and one private subnet.
- An Internet Gateway and security groups.
- One automatically assigned public IPv4 address.
- An 8 GB gp3 EBS root volume.
- A separate 10 GB gp3 EBS data volume.
- Weekly EBS snapshots for data recovery.
- A private Amazon S3 Standard bucket with versioning.
- An IAM instance profile for authorized AWS access.
- Docker and Docker Compose for application deployment.
- Flask and PostgreSQL containers.

No NAT Gateway, VPN connection, load balancer, or additional EC2 instance is included in the preliminary architecture.

## 4. Workload and Pricing Assumptions

| Parameter | Assumption |
|---|---|
| Operating days | Monday–Friday |
| Daily operating hours | 6 hours |
| Planned operating period | 9:00 AM–3:00 PM |
| Average monthly hours | 730 hours |
| Estimated EC2 runtime | 130.36 hours/month |
| EC2 instance type | t3.small |
| EC2 operating system | Linux |
| EC2 tenancy | Shared |
| EC2 purchasing option | On-Demand |
| EBS availability | Retained throughout the month |
| EBS snapshot frequency | Weekly |
| Estimated changed data per snapshot | 1 GB |
| S3 total storage | 1 GB/month |
| S3 write and listing requests | 1,000/month |
| S3 read and other requests | 10,000/month |
| Estimated S3 inbound data transfer | 1 GB/month |
| Estimated S3 outbound data transfer | 10 GB/month |
| Public IPv4 allocation | Automatically assigned during EC2 operation |

These assumptions represent a small academic application workload. They are not based on measured production traffic.

The operating schedule is subject to AWS Academy session limits, resource availability, and instructor approval.

## 5. Detailed Resource Cost Estimation

### 5.1 Amazon EC2

The selected instance is t3.small, a burstable general-purpose instance with 2 vCPUs and 2 GiB of memory.

The instance is intended to host the Flask application and PostgreSQL database using Docker Compose.

The estimated monthly runtime is calculated as follows:

    Monthly runtime = 730 × (5 / 7) × (6 / 24)
                    = 130.36 hours

Using an estimated On-Demand hourly rate of $0.0208:

    Monthly EC2 cost = 130.36 × $0.0208
                     ≈ $2.71

The instance will be stopped when it is not required to reduce unnecessary compute charges.

The selected instance type remains subject to performance testing and AWS Academy availability.

Additional T3 surplus CPU credit charges are not included in the baseline estimate.

### 5.2 Amazon EBS — Root Volume

The root volume stores the Linux operating system, installed software, and container runtime components.

| Parameter | Value |
|---|---|
| Volume type | gp3 |
| Volume size | 8 GB |
| Number of volumes | 1 |
| Monthly duration | 730 hours |
| Provisioned IOPS | 3,000 |
| Provisioned throughput | 125 MB/s |
| Snapshot storage | Not included |

    Monthly root volume cost = 8 × $0.08
                             = $0.64

The root volume remains allocated while the EC2 instance is stopped.

### 5.3 Amazon EBS — Data Volume

A separate EBS volume is planned for persistent PostgreSQL data.

The volume will be attached to the EC2 instance in the same Availability Zone and mounted on the host. PostgreSQL will access the persistent storage through a Docker bind mount.

| Parameter | Value |
|---|---|
| Volume type | gp3 |
| Volume size | 10 GB |
| Number of volumes | 1 |
| Monthly duration | 730 hours |
| Provisioned IOPS | 3,000 |
| Provisioned throughput | 125 MB/s |

    Monthly data volume cost = 10 × $0.08
                             = $0.80

The data volume remains allocated throughout the month to preserve application data.

### 5.4 EBS Snapshots

Weekly EBS snapshots are planned to support backup and recovery.

The AWS Pricing Calculator configuration includes:

- Weekly snapshot frequency.
- Estimated changed data of 1 GB per snapshot.
- No snapshot restoration operations in the baseline estimate.

The exported calculator estimate combines the data volume and snapshot costs.

    Combined data volume and snapshot cost = $1.37

    Estimated snapshot cost = $1.37 − $0.80
                            = $0.57/month

The snapshot component is derived from the combined calculator result rather than a separately exported cost item.

The 1 GB changed-data assumption is conservative and was selected because the calculator did not accept the initially proposed fractional value.

Actual snapshot costs depend on stored blocks, data changes, snapshot frequency, and retention duration.

A limited snapshot retention policy will be defined during implementation to prevent uncontrolled storage growth.

### 5.5 Amazon S3

Amazon S3 Standard will store uploaded lost-and-found item images.

The bucket is planned to use versioning, Block Public Access, and authorized access through IAM permissions or short-lived presigned URLs.

The estimated 1 GB storage allocation includes current objects and retained previous versions.

| Component | Calculation | Estimated Monthly Cost |
|---|---|---:|
| S3 Standard storage | 1 GB × $0.023 | $0.023 |
| PUT, COPY, POST, LIST | 1,000 requests | $0.005 |
| GET and other requests | 10,000 requests | $0.004 |
| Total before data transfer | | $0.032 |

The estimated monthly storage and request cost is approximately $0.03.

The storage and request breakdown is calculated using the assumed unit prices and is consistent with the combined calculator estimate.

### 5.6 Data Transfer

The preliminary workload assumes:

- 1 GB of monthly inbound internet data transfer.
- 10 GB of monthly outbound internet data transfer.

Inbound internet data transfer is estimated at $0.00.

For conservative budgeting, outbound data transfer is calculated without applying a free data transfer allowance.

    Outbound data transfer = 10 × $0.09
                           = $0.90/month

Therefore:

    S3 and data transfer cost = $0.032 + $0.90
                              ≈ $0.93/month

This matches the combined S3 estimate exported from AWS Pricing Calculator.

A lower-cost scenario may apply if sufficient AWS free internet data transfer allowance is available.

The allowance is shared across eligible AWS services and must not be assumed to be exclusively available to this project.

Additional internet traffic generated by the EC2 application, including HTML responses and other application data, is not separately quantified in the current estimate.

### 5.7 Public IPv4 Address

The application requires a public IPv4 address to provide internet access to the EC2-hosted application.

The AWS Pricing Calculator configuration includes:

- One in-use public IPv4 address.
- Zero idle public IPv4 addresses.

The calculator estimates the address cost using continuous monthly allocation.

    Calculator IPv4 cost = 730 × $0.005
                         = $3.65/month

However, the proposed architecture uses an automatically assigned public IPv4 address rather than a permanently allocated Elastic IP.

The address is expected to be released when the EC2 instance is stopped.

Therefore, the adjusted estimate uses the
