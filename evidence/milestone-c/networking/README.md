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
