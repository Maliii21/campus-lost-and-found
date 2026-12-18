# Final AWS Cost Analysis

## 1. Project Information

- Project: Campus Lost-and-Found
- Milestone: C
- Related Issue: #13
- Responsible Member: Andrew Gamal
- Analysis Date: December 18, 2026
- Region: us-east-1
- Pricing Model: On-Demand
- Target Monthly Cost: $5–$7

## 2. Preliminary and Deployed Infrastructure

| Resource | Preliminary Plan | Verified Deployment |
|---|---|---|
| EC2 | t3.small | t3.small |
| Root EBS | 8 GiB gp3 | 8 GiB gp3 |
| Data EBS | 10 GiB gp3 | 10 GiB encrypted gp3 |
| Snapshots | Weekly backups | One completed snapshot verified |
| S3 | Private versioned bucket | Private versioned bucket |
| Public IPv4 | Automatically assigned | Automatically assigned |

Both EBS volumes use 3,000 IOPS and 125 MiB/s throughput, which are within the gp3 baseline performance allocation.

## 3. Monthly Cost Estimate

The estimate retains the preliminary workload assumptions of six operating hours per weekday, approximately 130.36 EC2 operating hours per month, and continuous storage retention.

| Component | Calculation | Monthly Cost |
|---|---|---:|
| EC2 | 130.36 × $0.0209 | $2.7245 |
| Root EBS | 8 × $0.08 | $0.6400 |
| Data EBS | 10 × $0.08 | $0.8000 |
| EBS snapshots | Preliminary allowance | $0.5700 |
| S3 storage | 1 GB × $0.023 | $0.0230 |
| S3 requests | Planned workload | $0.0090 |
| Internet data transfer | 10 GB × $0.09 | $0.9000 |
| Public IPv4 | 130.36 × $0.005 | $0.6518 |
| **Total** | | **$6.32** |

The internet data transfer estimate is conservative and excludes any applicable free data transfer allowances or Learner Lab credits.

The estimate is rounded to two decimal places after summation.

Snapshot, S3 and data transfer assumptions are retained from the preliminary estimate. They do not represent measured monthly consumption.

## 4. Comparison with Preliminary Estimate

The preliminary document uses an EC2 hourly rate of $0.0208. The updated AWS T3 pricing page lists $0.0209 per hour for Linux in Northern Virginia.

Using the same assumptions, the reconstructed preliminary monthly estimate is approximately $6.31, compared with the updated estimate of $6.32.

The preliminary document ends with an incomplete IPv4 calculation. Therefore, its total was reconstructed using the documented runtime and resource assumptions.

The estimated monthly cost remains within the original $5–$7 target.

## 5. Observed Resource Usage

On December 18, 2026:

- Both EBS volumes were attached and in use.
- The 10 GiB data volume was encrypted.
- One encrypted EBS snapshot was completed.
- S3 contained one application image and two test file versions.
- Listed S3 object versions contained 21,585 bytes in total.
- Observed CPU utilization remained low during the monitoring period.
- EC2 CPU credit mode was Unlimited.

The Learner Lab dashboard displayed $0 used out of $50. This value may be delayed and cannot establish the actual cost incurred.

## 6. Potential Additional Charges

- T3 Unlimited surplus CPU credits.
- Additional EBS snapshots and retained storage.
- Temporary recovery volumes.
- Noncurrent S3 object versions.
- Additional S3 requests and internet data transfer.
- Additional EC2 application traffic.
- Unnecessary public IPv4 allocations.
- Optional paid monitoring features.

AWS lists Linux T3 surplus CPU credits at $0.05 per vCPU-hour. Actual surplus credit charges were not measured and are excluded from the baseline estimate.

## 7. Cost Optimization

The project uses a single EC2 instance, baseline gp3 performance, a private S3 bucket and existing monitoring capabilities.

Stopping EC2 when idle reduces compute and automatically assigned public IPv4 costs. Storage resources remain allocated and may continue generating charges.

Snapshot retention and S3 version retention should be reviewed before final cleanup.

## 8. Limitations and Conclusion

The estimated monthly operating cost is $6.32 under the stated assumptions.

Actual monthly runtime, billed snapshot storage, complete request counts and total data transfer were not measured. Detailed billing charges and applicable credit allowances were not verified.

The estimate is suitable for academic budget planning but must not be interpreted as an actual AWS invoice.

## 9. References

Pricing reviewed on December 18, 2026.

- AWS EC2 T3 Instances: https://aws.amazon.com/ec2/instance-types/t3/
- AWS EC2 On-Demand Pricing: https://aws.amazon.com/ec2/pricing/on-demand/
- AWS EBS Pricing: https://aws.amazon.com/ebs/pricing/
- AWS VPC Pricing: https://aws.amazon.com/vpc/pricing/
- Project preliminary estimate: `docs/cost/preliminary-cost-estimate.md`
- AWS S3 Pricing: https://aws.amazon.com/s3/pricing/
