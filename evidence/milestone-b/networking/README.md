# Milestone B - Networking evidence (Issue #4)

Screenshots from the AWS console and terminal. Account ID, e-mail, public IP addresses and the administrator
source IP were blacked out before publication.

| File | Shows |
|---|---|
| 01-vpc-list | Custom VPC `campus-lost-and-found-vpc` available |
| 02-vpc-details | VPC details, CIDR 10.0.0.0/16, DNS hostnames and resolution enabled |
| 03-vpc-cidr-associated | IPv4 CIDR 10.0.0.0/16 associated |
| 04-subnets-list | Subnets in the VPC |
| 05-public-subnet-details | Public subnet 10.0.1.0/24 |
| 06-private-subnet-details | Private subnet 10.0.2.0/24 |
| 07-route-tables-list | Route tables |
| 08-public-route-table-routes | Public route table (local + default route to IGW) |
| 09-private-route-table | Private route table |
| 10-internet-gateway-created | Project Internet Gateway |
| 11-internet-gateways-attached | Internet Gateway attached to the VPC |
| 12-security-groups-list | Security groups |
| 13-app-sg-details-inbound-rules | Application SG with two inbound rules |
| 14-cloudshell-network-and-ec2-script-output | CloudShell output of network and EC2 scripts (first instance, later replaced) |
| 15-ssh-login-success | Authorized SSH login to the instance (10.0.1.x) |
| 16-ec2-instances-list-running | Instance running, t3.small, checks passed, us-east-1a |
| 17-ec2-instance-summary | Instance summary |
| 18-ec2-networking-details | Subnet, VPC, IMDSv2 required |
| 19-ec2-ami-details | AMI id and name |
| 20-ec2-security-tab-iam-role | IAM role LabRole and security group |
| 21-ec2-sg-inbound-rules | Inbound rules: TCP 5000 and TCP 22 (no 5432) |
| 22-troubleshooting-cidr-error-cloudshell | Malformed CIDR error (missing /32) and its correction |
| 23-server-docker-versions | Docker 25.0.14, Docker Compose v2.29.7 and Git 2.50.1 on the server, and empty `docker ps` |

Note: screenshots 15 and 23 were taken before the SSH key was rotated, so they show the previous key file name. The current key is documented in `docs/aws/server-bootstrap.md`.
