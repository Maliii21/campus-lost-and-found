# Security Groups

Related issues: #4, #10 | Requirements: R2, T6 | Owner: Catherine Adel

## 1. Application security group: `campus-lost-and-found-app-sg` (`sg-0336ffa0e16271c15`)

### Inbound

| Protocol / Port | Source | Justification |
|---|---|---|
| TCP 5000 | `<0.0.0.0/0 or restricted CIDR>` | Flask app access during the approved demonstration window. Remove or narrow outside the window. |
| TCP 22 | `<administrator IP>/32` | SSH administration only from authorized administrator address(es). Never 0.0.0.0/0. |
| TCP 5432 | **no rule** | PostgreSQL must never be reachable from outside. Flask reaches it over the internal Compose network. |

### Outbound

Default allow-all is kept. Justification: package installation (dnf, Docker Hub, GitHub for the Compose plugin),
and AWS API/S3 access from the Flask container. Restricting egress further is possible with VPC endpoints but
was not implemented. `<update if you change this>`

## 2. Traffic paths

- **User -> application:** browser -> Internet -> IGW -> EC2 public IP:5000 -> SG allows 5000 -> Docker host port mapping -> Flask container.
- **Application -> database:** Flask container -> Compose internal network -> `db:5432` (PostgreSQL container). Port 5432 is **not** in the `ports:` section of `compose.yaml`, so it is not bound on the host either.
- **Administrator -> server:** admin IP -> TCP 22 (SG-restricted) -> EC2.
- **Application -> S3:** Flask container -> EC2 instance profile credentials -> S3 over the Internet (no NAT / endpoint).

## 3. Defense in depth for PostgreSQL

1. No security group rule for 5432.
2. No host port publishing in Compose.
3. Container only attached to the internal Compose network.

## 4. Validation results

See `tests/network-security-results.md`.
