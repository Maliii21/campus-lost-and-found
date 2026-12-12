# VPC Configuration

Related issues: #4, #10 | Requirement: R2 | Owner: Catherine Adel

## 1. Resources

| Resource | Value | Purpose |
|---|---|---|
| VPC | 10.0.0.0/16 - `vpc-0af625a9f5ba900db` | Isolated network for the project; DNS support + hostnames enabled |
| Public subnet | 10.0.1.0/24 - `subnet-01dd75d237752c354` | Hosts the EC2 instance that will run the Flask and PostgreSQL containers |
| Private subnet | 10.0.2.0/24 - `subnet-08278e06d0da8607d` | Reserved for future internal-tier resources; currently empty |
| Internet Gateway | `igw-063de072297a750be` | Internet connectivity for the public subnet only |
| Public route table | `rtb-05e8bf560cf99a7e9` | `10.0.0.0/16 -> local`, `0.0.0.0/0 -> IGW`; associated with the public subnet |
| Private route table | `rtb-087b71c0feda1b592` | `10.0.0.0/16 -> local` only; associated with the private subnet |

No NAT Gateway exists (about $0.045/h plus data charges, unnecessary here).

## 2. Why the private subnet is unused

The architecture runs both containers on one EC2 instance, so the database is isolated by the Docker Compose
internal network and by an unpublished port 5432, not by a separate subnet. The private subnet is kept as a
correctly isolated, zero-cost placeholder that demonstrates the design for a future multi-tier split
(for example, moving PostgreSQL to its own instance).

## 3. Verification (Issue #10)

Verified with `scripts/aws/03-verify-infra.sh` on 2026-12-12 (account ID and administrator IP sanitized).
Output: `evidence/milestone-c/networking/infra-verification.txt`; screenshots: `01a`-`01c` in the same folder.
Route table associations and subnet settings were additionally confirmed in the AWS console
(`02` to `08` in `evidence/milestone-c/networking/`).

| Check | Expected | Actual | Status |
|---|---|---|---|
| VPC CIDR | 10.0.0.0/16 | 10.0.0.0/16 | PASS |
| Public RT default route | 0.0.0.0/0 -> IGW | 0.0.0.0/0 -> igw-063de072297a750be | PASS |
| Private RT default route | none | only `10.0.0.0/16 local` | PASS |
| NAT Gateway | none | none in the VPC | PASS |
| Instance placement | public subnet, t3.small | subnet-01dd75d237752c354, t3.small | PASS |
| Subnets | public 10.0.1.0/24 (auto-assign IP), private 10.0.2.0/24 | matches (MapPublicIpOnLaunch True / False) | PASS |
| Route table associations | public subnet -> public RT, private subnet -> private RT (explicit, not the main table) | confirmed in console (`02`, `05`, `06`) | PASS |
| Internet Gateway attachment | attached to the project VPC | state Attached (`07`) | PASS |