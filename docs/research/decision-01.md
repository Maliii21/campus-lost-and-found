# Decision 01 — EC2 Instance Type Selection

**Project:** Campus Lost-and-Found

**Course:** CSE363 — Cloud Computing

**Related Issue:** #9 | **Requirements:** R1, R8

**Author:** Maryam Elhabal | **Date:** 17 December 2026

## 1. Decision Question

Which EC2 instance type provides an appropriate balance between computing resources and cost for hosting Flask and PostgreSQL on a single instance?

## 2. Alternatives

- **A — t3.micro:** A lower-cost burstable instance suitable for lightweight workloads with limited memory requirements.
- **B — t3.small:** A burstable instance offering additional memory and baseline CPU capacity at a higher cost.

Both alternatives preserve the required single-EC2 architecture.

## 3. Criteria

| Criterion | t3.micro | t3.small |
|---|---:|---:|
| vCPUs | 2 | 2 |
| Memory | 1 GiB | 2 GiB |
| Baseline CPU per vCPU | 10% | 20% |
| CPU credits per hour | 12 | 24 |
| Estimated hourly cost | $0.0104 | $0.0208 |
| Estimated monthly compute cost | $1.36 | $2.71 |
| Memory headroom | Lower | Higher |

## 4. Sources

- [AWS EC2 T3 Instances](https://aws.amazon.com/ec2/instance-types/t3/)
- [AWS Prescriptive Guidance — Instance Sizing](https://docs.aws.amazon.com/prescriptive-guidance/latest/optimize-costs-microsoft-workloads/right-size-selection.html)

## 5. Evidence

- **Observed:** Catherine Adel provisioned a t3.small instance in us-east-1a. All three instance status checks passed, and Docker and Docker Compose were installed.
- **Estimated:** Monthly compute costs use the preliminary operating assumption of 130.36 hours and the reference hourly rates shown above.
- **Engineering opinion:** Additional memory and CPU capacity provide greater headroom for the operating system, Docker, Flask, and PostgreSQL.

Supporting evidence: [EC2 Configuration](../aws/ec2-configuration.md) and [Preliminary Cost Estimate](../cost/preliminary-cost-estimate.md).

## 6. Choice and Justification

Alternative B, t3.small, is selected, consistent with the instance provisioned by Catherine Adel.

It provides twice the memory and baseline CPU capacity of t3.micro for approximately $1.36 in additional monthly compute cost before rounding.

The additional resources are preferable for hosting both application services within the required single-EC2 architecture while supporting the preliminary project budget.

## 7. Limitations

Neither instance type has been comparatively load-tested. The selection is based on documented specifications, estimated costs, and engineering judgment rather than measured application performance.

Pricing estimates exclude storage, networking, and surplus CPU credit charges. Final AWS application verification remains pending.

The selection may be reconsidered if measured resource utilization demonstrates that t3.micro can reliably support the workload.