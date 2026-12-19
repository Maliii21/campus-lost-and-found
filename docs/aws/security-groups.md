# Security Groups

Related issues: #4, #10 | Requirements: R2, T6
Owner: Catherine Adel
Final infrastructure reproduction: Omar Ali
Final validation: Maryam Elhabal

## 1. Final application security group

Name: campus-lost-and-found-app-sg
ID: sg-0e1bfbbfed6c89780

### Inbound rules

| Protocol / Port | Source | Justification |
|---|---|---|
| TCP 5000 | <AUTHORIZED_IP>/32 | Restricted application access during testing and demonstration |
| TCP 22 | <ADMIN_IP>/32 | Authorized SSH administration only |
| TCP 5432 | No inbound rule | Prevent direct external PostgreSQL access |

During final validation, TCP ports 22 and 5000 were restricted to the same authorized IPv4 address.

Personal public IP addresses are omitted from this document.

### Outbound rules

Default outbound access is retained for package installation, container image downloads, GitHub access, and AWS API/S3 communication.

Further outbound restriction was not implemented.

## 2. Traffic paths

- Authorized user -> Internet -> Internet Gateway -> EC2 public IPv4:5000 -> Security Group -> Docker host port mapping -> Flask.
- Flask -> Docker Compose bridge network -> db:5432 -> PostgreSQL.
- Authorized administrator -> TCP 22 -> Security Group -> EC2 SSH service.
- Flask -> S3 over HTTPS using temporary instance profile credentials.

The Docker Compose bridge network is not configured as an internal-only network because the application requires outbound S3 connectivity.

## 3. PostgreSQL protection

PostgreSQL is protected by two independently verified controls:

1. No inbound security group rule permits TCP 5432.
2. PostgreSQL has no published host port.

The deployed database container reported empty host port bindings: {}.

Flask accesses PostgreSQL using the Compose service name db and port 5432.

## 4. Final validation results

Validation dates: 2026-12-18 and 2026-12-19.

| Test | Expected result | Actual result | Status |
|---|---|---|---|
| NET-01: Application reachability | HTTP 200 | HTTP 200 in 0.355031 seconds | PASS |
| NET-02: External PostgreSQL access | Connection blocked | TCP timeout after 5.014 seconds | PASS |
| NET-03: Unauthorized SSH access | Connection blocked | Blocked from an unauthorized Wi-Fi network; authorized TCP 22 access succeeded before and after | PASS |
| Authorized SSH access | Successful connection | TCP connection and SSH login successful | PASS |
| PostgreSQL host port publishing | No host binding | Empty port bindings | PASS |
| Infrastructure verification | All checks passed | 10/10 checks passed | PASS |

## 5. Unauthorized SSH Verification

### Initial Verification — 2026-12-18

AWS CloudShell was initially used as an external test client because a second local Internet connection was unavailable.

The TCP connection attempt timed out after 5.01 seconds, while authorized SSH access succeeded.

The initial result was conditional because routing limitations between CloudShell and the target address could not be independently excluded.

### Final Verification — 2026-12-19

A follow-up test was performed using the same Windows workstation connected to two different Internet networks.

| Verification | Result |
|---|---|
| Authorized mobile hotspot TCP 22 access before testing | Successful |
| Alternative Wi-Fi public IP outside the authorized CIDR | Confirmed |
| Alternative Wi-Fi Internet connectivity | Successful |
| Alternative Wi-Fi outbound TCP 22 access to GitHub | Successful |
| Alternative Wi-Fi TCP 22 access to EC2 | Blocked |
| Authorized mobile hotspot TCP 22 access after testing | Successful |

No security group rules were modified or weakened during testing.

The follow-up results provide practical verification of the configured SSH access restriction and resolve the outstanding NET-03 test.

**Final NET-03 status: PASS.**

The initial CloudShell limitation is retained as historical context.

## 6. Evidence and implementation history

The original configuration and December 12 evidence were produced by Catherine Adel.

The final shared infrastructure was reproduced by Omar Ali and validated by Maryam Elhabal on 2026-12-18.

Final evidence:

- evidence/milestone-c/networking/10-application-reachability.png
- evidence/milestone-c/networking/11-blocked-postgresql-access.png
- evidence/milestone-c/networking/12-blocked-unauthorized-ssh.png
- evidence/milestone-c/networking/13-authorized-ssh-access.png
- evidence/milestone-c/networking/14-final-deployment-verification.png
- evidence/milestone-c/networking/15a-final-infrastructure-verification.png
- evidence/milestone-c/networking/15b-final-infrastructure-verification.png
- evidence/milestone-c/network-security/net-03/01-authorized-ssh-before.png
- evidence/milestone-c/network-security/net-03/02-unauthorized-ssh-test.png
- evidence/milestone-c/network-security/net-03/03-authorized-ssh-after.png

Detailed connectivity results are maintained in tests/network-security-results.md.
