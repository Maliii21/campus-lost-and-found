# AWS scripts (Issues #4 and #10)

Run from AWS CloudShell or a terminal with the AWS Academy Learner Lab credentials
(AWS Details -> AWS CLI). Credentials expire with the lab session - never commit them.

| Order | Script | Issue | Purpose |
|---|---|---|---|
| 1 | `01-create-network.sh` | #4 | VPC, 2 subnets, IGW, 2 route tables, security group |
| 2 | `02-launch-ec2.sh` | #4 | Key pair, EC2 in the public subnet with `LabInstanceProfile` |
| 3 | `bootstrap.sh` | #4 | Run on the EC2: Docker + Compose plugin + Git |
| 4 | `03-verify-infra.sh` | #10 | Read-only PASS/FAIL review of VPC, routes, SG, instance |
| 5 | `04-network-tests.sh` | #10 | Allowed path + 2 blocked-path tests (run from an external client) |
| - | `get-public-ip.sh` | #10 | Current public IP after every stop/start |
| - | `99-cleanup-stop.sh` | both | Stop the instance when not working |

`.aws-state.env` (created next to the scripts) holds resource IDs. Add this line to `.gitignore`:

    scripts/aws/.aws-state.env
