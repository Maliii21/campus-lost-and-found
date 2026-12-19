# Network Security Test Results

Project: Campus Lost-and-Found
Milestone C | Issue #10 | Requirements: T1, T6

Original test preparation: Catherine Adel
Final test execution: Maryam Elhabal
Test dates: 2026-12-18 and 2026-12-19

## 1. Environment

| Item | Value |
|---|---|
| Region / AZ | us-east-1 / us-east-1a |
| EC2 instance type | t3.small |
| Instance ID | i-072e45bbff88917e8 |
| Application endpoint | http://<EC2_PUBLIC_IP>:5000 |
| Authorized SSH range | Single authorized IPv4 /32 |
| Authorized client | Windows PowerShell, mobile hotspot |
| Unauthorized client | AWS CloudShell (initial test); Windows PowerShell on a separate Wi-Fi network (final verification) |
| Database | PostgreSQL 16 |
| Deployment | Docker Compose on Amazon Linux 2023 |

Public IP addresses are sanitized.

## 2. Results

| ID | Test | Expected | Actual | Status |
|---|---|---|---|---|
| NET-01 | Allowed application access | HTTP 200 | HTTP 200, 0.355031s | PASS |
| NET-02 | Blocked PostgreSQL access | Connection fails | Timeout, 5.014s | PASS |
| NET-03 | Unauthorized SSH access | Connection fails | Unauthorized TCP connection failed; authorized connections succeeded before and after | PASS |
| NET-04 | No inbound rule for 5432 | No rule | No rule present | PASS |
| NET-05 | No database host port mapping | No binding | Empty bindings | PASS |
| NET-06 | Private subnet routing | No IGW route | Local route only | PASS |

Summary: six PASS results and zero failed or conditional results.

## 3. Detailed test execution

### NET-01 - Allowed application access

Time: 20:30:23 local time (UTC+2).

Source: authorized Windows client.

Command:

    curl.exe --connect-timeout 10 --max-time 20 -sS -o NUL -w "HTTP Status: %{http_code}\nResponse Time: %{time_total}s\n" "http://${EC2_IP}:5000/"

Actual output:

    HTTP Status: 200
    Response Time: 0.355031s

Test-NetConnection also returned TcpTestSucceeded: True.

Evidence: evidence/milestone-c/networking/10-application-reachability.png

### NET-02 - Blocked PostgreSQL access

Time: 20:33:01 local time (UTC+2).

Source: external Windows client.

Command:

    curl.exe -v --connect-timeout 5 --max-time 10 "telnet://${EC2_IP}:5432"

Actual result:

    Failed to connect after 5014 ms: Timeout was reached
    Curl exit code: 28

Evidence: evidence/milestone-c/networking/11-blocked-postgresql-access.png

### NET-03 - Unauthorized SSH access

Time: 18:37:02 UTC.

Source: AWS CloudShell, outside the authorized SSH CIDR.

The initial curl attempt could not run because Telnet support was disabled.

A Python socket connection to TCP port 22 was then attempted with a five-second timeout.

Actual output:

    TCP connection: TIMEOUT
    Elapsed time: 5.01s

A subsequent authorized SSH test at 20:38:21 local time returned:

    TcpTestSucceeded: True

SSH login from the authorized client succeeded.

Evidence:

- evidence/milestone-c/networking/12-blocked-unauthorized-ssh.png
- evidence/milestone-c/networking/13-authorized-ssh-access.png

#### NET-03 Follow-up Verification — 2026-12-19

The initial CloudShell result was conditional because routing limitations could not be excluded.

A follow-up test was performed using the same Windows workstation connected to two different Internet networks.

The authorized mobile hotspot public IPv4 address matched the security group SSH rule. The alternative Wi-Fi network had a different public IPv4 address outside the authorized CIDR.

No security group rules were modified during the test.

| Time (UTC+2) | Verification | Expected | Actual | Status |
|---|---|---|---|---|
| 13:49:18 | Authorized EC2 TCP 22 access | True | True | PASS |
| 13:49:59 | Alternative network public IP | Different and unauthorized | Different and unauthorized | PASS |
| 13:49:59 onward | Internet connectivity to TCP 443 | True | True | PASS |
| 13:49:59 onward | Unauthorized EC2 TCP 22 access | False | False | PASS |
| Before 13:52:05 | Alternative network TCP 22 access to GitHub | True | True | PASS |
| 13:52:05 | Authorized EC2 TCP 22 reverification | True | True | PASS |

Commands used:

    Get-Date
    (Invoke-RestMethod "https://api.ipify.org").Trim()
    Test-NetConnection <EC2_PUBLIC_IP> -Port 22
    Test-NetConnection www.google.com -Port 443
    Test-NetConnection github.com -Port 22

The successful outbound TCP 22 connection to GitHub confirmed that the alternative network did not generally block outbound SSH traffic.

The authorized connection succeeded both before and after the unauthorized connection attempt.

These results provide practical evidence that the configured SSH access restriction operates as expected.

**Final NET-03 status: PASS.**

The previous conditional CloudShell result is retained as historical evidence and superseded by this follow-up verification.

Evidence:

- [Authorized SSH before](../evidence/milestone-c/network-security/net-03/01-authorized-ssh-before.png)
- [Unauthorized SSH and outbound connectivity test](../evidence/milestone-c/network-security/net-03/02-unauthorized-ssh-test.png)
- [Authorized SSH after](../evidence/milestone-c/network-security/net-03/03-authorized-ssh-after.png)

### NET-04 - Security group review

Command:

    aws ec2 describe-security-groups --group-ids sg-0e1bfbbfed6c89780 --region us-east-1

Actual result:

- TCP 22 restricted to an authorized IPv4 /32.
- TCP 5000 restricted to an authorized IPv4 /32.
- No inbound rule for TCP 5432.

Status: PASS.

### NET-05 - Database host port isolation

Commands:

    docker compose -f compose.yaml -f compose.aws.yaml ps
    docker inspect "$(docker compose -f compose.yaml -f compose.aws.yaml ps -q db)" --format '{{json .HostConfig.PortBindings}}'

Actual result:

    PostgreSQL Host Port Bindings: {}

Both containers were healthy. PostgreSQL exposed its container port without publishing it on the EC2 host.

Evidence: evidence/milestone-c/networking/14-final-deployment-verification.png

### NET-06 - Private subnet routing

Command:

    bash scripts/aws/03-verify-infra.sh

Actual result:

- Private route table contains only the local VPC route.
- No Internet Gateway or NAT Gateway route.
- No NAT Gateway in the project VPC.
- All ten infrastructure verification checks passed.

Evidence:

- evidence/milestone-c/networking/15a-final-infrastructure-verification.png
- evidence/milestone-c/networking/15b-final-infrastructure-verification.png

## 4. Additional recovery verification

A complete EC2 stop/start test was performed with both application and database containers deployed.

After restart:

- Application returned HTTP 200 in 0.580634 seconds.
- Docker started automatically.
- EBS mounted automatically.
- Both containers became healthy.
- Both existing database records were retained.

Result: PASS.

See docs/operations/ec2-restart.md for the full procedure and evidence.

## 5. Limitations

- The initial CloudShell timeout on 2026-12-18 was inconclusive because routing limitations could not be excluded.
- The follow-up verification on 2026-12-19 resolved the outstanding unauthorized SSH connectivity test using two separate Internet networks.
- Both networks were tested using the same physical workstation.
- TCP connectivity tests provide practical verification of access restrictions but do not independently identify every network component responsible for packet filtering.
- No security group rules were weakened during testing.
- The public IPv4 address changed after EC2 stop/start.
- S3 image rendering was not separately tested during the original restart verification.

The original infrastructure verification evidence from 2026-12-12 is retained for historical reference.
