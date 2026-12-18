# Milestone C - Networking evidence (Issue #10)

Screenshots from the AWS console and terminal. Account ID, e-mail, public IP addresses and the administrator
source IP were blacked out before publication.

| File | Shows |
|---|---|
| infra-verification.txt | Output of `scripts/aws/03-verify-infra.sh` (2026-12-12), all checks PASS |
| 01a / 01b / 01c-infra-verification-* | Screenshots of the same verification output |
| 02-public-rt-subnet-associations | Public route table: explicit association with the public subnet 10.0.1.0/24; no subnet left on the main table |
| 03-public-subnet-details-route-table | Public subnet 10.0.1.0/24, us-east-1a, auto-assign public IPv4 = Yes, route table = public RT |
| 04-private-subnet-details-route-table | Private subnet 10.0.2.0/24, us-east-1a, auto-assign public IPv4 = No, route table = private RT |
| 05-private-rt-details-explicit-association | Private route table (not the main table) explicitly associated with the private subnet |
| 06-private-rt-subnet-associations | Private route table subnet associations |
| 07-internet-gateway-attached | Internet Gateway attached to the project VPC |
| 08-public-rt-routes | Public route table routes: 10.0.0.0/16 local and 0.0.0.0/0 to the Internet Gateway |
| 09-security-group-inbound-rules | Application security group: two inbound rules |

## Final shared infrastructure validation - 2026-12-18

The original evidence above relates to Catherine Adel's initial infrastructure.

The final shared infrastructure was reproduced by Omar Ali and validated by Maryam Elhabal.

| File | Evidence |
|---|---|
| 10-application-reachability.png | Authorized application access, HTTP 200 |
| 11-blocked-postgresql-access.png | External PostgreSQL connection timeout |
| 12-blocked-unauthorized-ssh.png | Unauthorized CloudShell SSH connection timeout |
| 13-authorized-ssh-access.png | Successful authorized TCP connection and SSH login |
| 14-final-deployment-verification.png | Healthy containers, unpublished database port, EBS mount and Docker status |
| 15a-final-infrastructure-verification.png | EC2, IAM profile, VPC, subnets and routing verification |
| 15b-final-infrastructure-verification.png | Security group verification and absence of NAT Gateway and Elastic IPs |
| 16-before-ec2-restart.png | Healthy application and database before stop/start |
| 17-ec2-stopped.png | EC2 instance stopped |
| 18-ec2-started.png | EC2 instance running after startup |
| 19-application-reachability-after-restart.png | HTTP 200 and authorized SSH after restart |
| 20-automatic-recovery-verification.png | Automatic Docker and EBS recovery, healthy containers and retained database records |

## Related evidence

- ../final-infrastructure/ - Final infrastructure reproduction and server bootstrap.
- ../storage/ - IAM, EBS persistence, snapshot recovery and S3 integration.

## Results

- Infrastructure verification: 10/10 checks passed.
- Network security: five PASS results and one conditional PASS.
- EC2 automatic recovery: PASS.

The unauthorized SSH timeout is consistent with the security group restrictions, but CloudShell routing limitations cannot be independently excluded.

Detailed results: ../../../tests/network-security-results.md

Recovery procedure: ../../../docs/operations/ec2-restart.md
