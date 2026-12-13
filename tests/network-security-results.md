# Network Security Test Results

Project: Campus Lost-and-Found | Milestone C | Issue #10 | Requirements: T1, T6
Tested by: Catherine Adel | Test date: `<YYYY-MM-DD>`

> Record only tests that were actually performed. Paste real output from `scripts/aws/04-network-tests.sh`
> (sanitize IPs where required). If a test cannot be performed, document the blocker and the instructor-approved alternative.

## 1. Environment

| Item | Value |
|---|---|
| Region / AZ | us-east-1 / `<>` |
| EC2 instance type | t3.small |
| Application endpoint | `http://<EC2_IP>:5000` (current as of test date) |
| Authorized SSH range | `<sanitized>` |
| Test client(s) | `<OS, network, public IP sanitized>` |

## 2. Results

| ID | Test | Expected | Actual | Status | Evidence |
|---|---|---|---|---|---|
| NET-01 | Allowed: client -> EC2:5000 (curl) | HTTP 200 | `<>` | `<>` | `evidence/milestone-c/networking/` |
| NET-02 | Blocked A: client -> EC2:5432 | Connection fails / times out | `<>` | `<>` | `<>` |
| NET-03 | Blocked B: unauthorized source -> EC2:22 | Connection fails / times out | `<>` | `<>` | `<>` |
| NET-04 | SG review: no inbound rule for 5432 | None present | `<>` | `<>` | `<>` |
| NET-05 | Compose: db has no host port mapping | `docker compose ps` shows no host binding for db | `<>` | `<>` | `<>` |
| NET-06 | Private subnet has no IGW route | No `igw-` route | `<>` | `<>` | `<>` |

## 3. Details per test

For each test paste: command, source conditions, expected, actual, timestamp.

### NET-01
```
<paste output>
```

## 4. Limitations / lab restrictions

- A timeout proves the packet did not get through but does not by itself distinguish a security group drop from a host firewall; NET-04/NET-05 provide the configuration evidence.
- `<other limitations>`
