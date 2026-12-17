# Decision 01 — EC2 Deployment Architecture

**Project:** Campus Lost-and-Found
**Course:** CSE363 — Cloud Computing
**Related Issue:** #9
**Related Requirements:** R1, R2, R6
**Author:** Maryam Elhabal
**Date:** 17 December 2026

## 1. Decision Question

Should Flask and PostgreSQL run in separate Docker containers on a single EC2 instance or on separate EC2 instances?

## 2. Alternatives

- **A — Single EC2:** Host Flask and PostgreSQL as cooperating Docker Compose services on one EC2 instance in the public subnet.
- **B — Separate EC2 instances:** Host Flask on a public EC2 instance and PostgreSQL on a separate EC2 instance in the private subnet, with controlled network access and an appropriate provisioning method.

## 3. Criteria

| Criterion | Single EC2 | Separate EC2 Instances |
|---|---|---|
| Compute cost | Lower expected cost | Higher expected cost |
| Deployment complexity | Lower | Higher |
| Security isolation | Container and network isolation | Instance and network isolation |
| Computing resources | Shared CPU and memory | Separate resources |
| Scalability | Limited independent scaling | Independent scaling |
| Failure isolation | Shared failure domain | Improved workload isolation |

## 4. Sources

- [Amazon EC2 On-Demand Pricing](https://aws.amazon.com/ec2/pricing/on-demand/)
- [Amazon EC2 Security Groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html)
- [Docker Compose Networking](https://docs.docker.com/compose/how-tos/networking/)

## 5. Evidence

- **Observed:** Catherine provisioned a t3.small EC2 instance with 2 vCPUs and 2 GiB RAM in us-east-1a. Infrastructure status checks passed, and Docker and Docker Compose were installed.
- **Observed:** Local Compose testing verified Flask-to-PostgreSQL communication and an unpublished database port. The AWS security group has no inbound rule for TCP 5432.
- **Estimated:** One t3.small costs approximately $0.0208/hour for compute, compared with $0.0416/hour for two identical instances, excluding storage, networking, and other charges.
- **Engineering opinion:** A single instance reduces infrastructure and operational complexity for the expected MVP workload.

Evidence: [EC2 configuration](../aws/ec2-configuration.md), [VPC configuration](../aws/vpc-configuration.md), [Security groups](../aws/security-groups.md), and [local verification results](../../tests/milestone-b-results.md).

## 6. Choice and Justification

Alternative A is selected. A single EC2 instance supports the required multi-container architecture while limiting cost and deployment complexity. PostgreSQL is isolated through Compose networking, an unpublished database port, and security group restrictions. The private subnet is reserved for future internal-tier resources without requiring a NAT Gateway.

The single-EC2 architecture is required by the course specification. The separate-instance alternative is evaluated as a potential future architecture rather than a compliant replacement for the required deployment.

## 7. Limitations

Both services share computing resources and a single instance failure domain. The selected instance size has not been validated through load testing, and final AWS application verification remains pending. Separate instances may become preferable if workload growth, stronger isolation, or independent scaling is required. No comparative performance measurements were conducted for this decision.