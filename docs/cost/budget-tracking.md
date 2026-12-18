# AWS Budget Tracking

## Project Information

- Project: Campus Lost-and-Found
- Responsible Member: Andrew Gamal
- Related Issues: #7 and #13
- Environment: AWS Academy Learner Lab
- Region: us-east-1

## Budget Monitoring Record

| Date | Total Budget | Displayed Usage | Displayed Remaining Budget |
|---|---:|---:|---:|
| December 18, 2026 | $50.00 | $0.00 | $50.00 |

The Learner Lab dashboard was active during the budget review. The displayed usage is an observed dashboard value, not a verified billing statement. Usage reporting may be delayed.

## Resource Usage

- One t3.small EC2 instance.
- One 8 GiB gp3 root volume.
- One 10 GiB encrypted gp3 data volume.
- One completed EBS snapshot.
- One private S3 bucket with versioning enabled.
- One automatically assigned public IPv4 address.

## Cost Control Measures

- Stop the EC2 instance when it is not required.
- Monitor Learner Lab credits regularly.
- Retain only necessary snapshots and object versions.
- Avoid unnecessary infrastructure and paid monitoring features.
- Coordinate resource cleanup with team members.
- Preserve required resources until demonstration and submission are complete.

## Cost Risks

EBS volumes, snapshots and S3 objects may continue generating storage charges while EC2 is stopped.

The EC2 instance uses Unlimited CPU credit mode, which may generate additional charges under sustained CPU utilization.

## Current Status

Budget monitoring was completed successfully. Detailed actual billing charges were not verified. The project remains within the displayed Learner Lab budget.