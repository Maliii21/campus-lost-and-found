# Decision 01 — EC2 Instance Type Selection

**Project:** Campus Lost-and-Found | **Course:** CSE363

**Issue:** #9 | **Requirements:** R1, R8

**Author:** Maryam Elhabal | **Updated:** 19 December 2026

**Status:** Final Selection — AWS Verified

## 1. Decision Question

Which EC2 instance type balances cost and resources for hosting Flask and PostgreSQL on a single instance?

## 2. Alternatives

- **A — t3.micro:** Lower-cost burstable instance.
- **B — t3.small:** Greater memory and baseline CPU capacity.

## 3. Comparison Criteria

| Criterion | t3.micro | t3.small |
|---|---:|---:|
| vCPUs | 2 | 2 |
| Memory | 1 GiB | 2 GiB |
| Baseline CPU per vCPU | 10% | 20% |
| CPU credits/hour | 12 | 24 |
| Preliminary hourly cost | $0.0104 | $0.0208 |
| Estimated cost at 130.36 operating hours | $1.36 | $2.71 |

## 4. Sources

[AWS T3 Instances](https://aws.amazon.com/ec2/instance-types/t3/) | [AWS Sizing Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/optimize-costs-microsoft-workloads/right-size-selection.html)

## 5. Supporting Evidence

- **Observed:** Final t3.small deployment passed all three EC2 status checks and application verification.
- **Measured:** Available system memory: 1.4 GiB; Flask: 100.7 MiB; PostgreSQL: 41.95 MiB.
- **Estimated:** Preliminary compute costs assume 130.36 operating hours.

Evidence: [EC2 configuration](../aws/ec2-configuration.md), [monitoring](../operations/monitoring.md), [deployment](../operations/aws-deployment.md), [final cost analysis](../cost/final-cost-analysis.md).

## 6. Choice and Justification

Select t3.small. Its doubled memory and baseline CPU capacity provide greater resource headroom at a higher cost. Successful AWS verification supports its suitability for the tested workload.

## 7. Limitations

No comparative load test was performed. Monitoring reflects the tested workload, not peak demand. Preliminary compute estimates exclude storage, networking, and surplus CPU credits.
