# VPC Configuration

Related issues: #4, #10 | Requirement: R2
Owner: Catherine Adel
Final infrastructure reproduction: Omar Ali
Final validation: Maryam Elhabal

## 1. Final resources

| Resource | Value | Purpose |
|---|---|---|
| Region | us-east-1 | AWS deployment region |
| Availability Zone | us-east-1a | EC2 and EBS placement |
| VPC | 10.0.0.0/16 - vpc-022dac1d4884cc6d5 | Isolated project network |
| Public subnet | 10.0.1.0/24 - subnet-0d0f4225556083310 | Hosts the EC2 instance |
| Private subnet | 10.0.2.0/24 - subnet-03544e44651f7cc0b | Reserved for future internal resources |
| Internet Gateway | igw-06954cb82237ddbf7 | Internet connectivity |
| Public route table | rtb-047c5e5dcfd4b271f | Local route and default route to IGW |
| Private route table | rtb-067e338855e98d0c5 | Local route only |
| NAT Gateway | None | Not required |
| Elastic IP | None | Auto-assigned public IPv4 is used |

## 2. Routing configuration

### Public subnet

- Associated with the public route table.
- Local route: 10.0.0.0/16.
- Default route: 0.0.0.0/0 through the Internet Gateway.
- Automatic public IPv4 assignment enabled.

### Private subnet

- Associated with the private route table.
- Local route: 10.0.0.0/16.
- No default route to an Internet Gateway or NAT Gateway.
- Automatic public IPv4 assignment disabled.
- No deployed application resources.

## 3. Architecture rationale

The Flask and PostgreSQL containers run on a single EC2 instance in the public subnet.

PostgreSQL is isolated from external access through security group restrictions and the absence of a published database host port.

The application communicates with PostgreSQL through the Docker Compose bridge network.

The private subnet is retained to demonstrate network segmentation and support a potential future multi-tier architecture.

A NAT Gateway is unnecessary for the selected architecture and would introduce additional operating costs.

## 4. Final verification

Validation date: 2026-12-18.

| Check | Actual result | Status |
|---|---|---|
| VPC CIDR | 10.0.0.0/16 | PASS |
| Public subnet | 10.0.1.0/24 | PASS |
| Private subnet | 10.0.2.0/24 | PASS |
| Instance placement | Public subnet | PASS |
| Internet Gateway | Attached | PASS |
| Public default route | Internet Gateway | PASS |
| Private route table | Local route only | PASS |
| NAT Gateway | None | PASS |

The final infrastructure verification script completed all 10 checks successfully.

## 5. Evidence and implementation history

Catherine Adel created the original network configuration and reusable provisioning scripts.

Omar Ali reproduced the final shared infrastructure, and Maryam Elhabal performed the final validation on 2026-12-18.

The original December 12 evidence is retained for historical reference.

Final evidence:

- evidence/milestone-c/final-infrastructure/
- evidence/milestone-c/networking/15a-final-infrastructure-verification.png
- evidence/milestone-c/networking/15b-final-infrastructure-verification.png

Verification script: scripts/aws/03-verify-infra.sh
