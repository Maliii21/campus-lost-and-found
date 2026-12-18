# AWS Infrastructure and Application Monitoring

## 1. Project Information

- Project: Campus Lost-and-Found
- Responsible Member: Andrew Gamal
- Related Issues: #7 and #13
- Milestone: C
- Monitoring Date: December 18, 2026
- Region: us-east-1
- Environment: AWS Academy Learner Lab

## 2. Objective

Monitor infrastructure availability, resource utilization, container health and application behavior using existing AWS monitoring capabilities and operating system tools.

## 3. EC2 Status Checks

The EC2 instance status was inspected using AWS CLI.

```powershell
aws ec2 describe-instance-status --instance-ids i-072e45bbff88917e8 --include-all-instances --output table --no-cli-pager
```

| Status Check | Actual Result |
|---|---|
| Instance state | Running |
| System status | OK |
| Instance status | OK |
| Attached EBS status | OK |

All three infrastructure status checks passed.

## 4. Amazon CloudWatch Monitoring

CloudWatch metrics were retrieved from the AWS/EC2 namespace using the get-metric-statistics operation.

The monitoring configuration included:

- Monitoring window: approximately one hour.
- Metric period: 300 seconds.
- Statistics: Average and Maximum.
- Target instance: i-072e45bbff88917e8.
- Returned datapoints: 12 per metric.

### 4.1 CPU Utilization

CPUUtilization measures the percentage of allocated EC2 compute capacity in use.

| Measurement | Observed Value |
|---|---:|
| Lowest average CPU utilization | 2.02% |
| Highest average CPU utilization | 2.41% |
| Highest recorded maximum | 3.30% |

CPU utilization remained low during the observed monitoring period.

### 4.2 Network Monitoring

NetworkIn and NetworkOut measure incoming and outgoing network traffic.

| Metric | Highest Average Datapoint | Highest Maximum Datapoint |
|---|---:|---:|
| NetworkIn | 628,928 bytes | 3,128,727 bytes |
| NetworkOut | 5,116.8 bytes | 13,634 bytes |

Network activity was observed successfully.

These values represent CloudWatch statistics rather than total monthly network traffic or billed data transfer.

No controlled load test was performed during this monitoring period.

## 5. Operating System Monitoring

The following commands were executed on the EC2 instance through authorized SSH access:

```bash
uptime
free -h
df -h
```

### Observed Results

| Metric | Actual Result |
|---|---|
| System uptime | Approximately 1 hour and 10 minutes |
| Load average | 0.00, 0.01, 0.00 |
| Total memory | 1.9 GiB |
| Used memory | 330 MiB |
| Available memory | 1.4 GiB |
| Swap | Not configured |
| Root filesystem utilization | 34% |
| Persistent EBS filesystem utilization | 1% |

The observed memory and disk utilization indicated sufficient available resources during the monitoring period.

## 6. Docker Container Monitoring

The following commands were used from the deployment directory:

```bash
docker compose -f compose.yaml -f compose.aws.yaml ps

docker stats --no-stream
```

| Container | Health | CPU Usage | Memory Usage |
|---|---|---:|---:|
| Flask application | Healthy | 0.01% | 100.7 MiB |
| PostgreSQL database | Healthy | 0.00% | 41.95 MiB |

Both containers were running and healthy during the inspection.

Docker statistics provide container-level resource utilization, complementing EC2 infrastructure metrics.

## 7. Application and Database Health

Application availability was verified using an HTTP request to the local application endpoint.

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/
```

**Actual result:** HTTP 200.

Database readiness was verified using:

```bash
docker compose -f compose.yaml -f compose.aws.yaml exec -T db pg_isready -U app_user -d lostfound
```

**Actual result:** PostgreSQL was accepting connections.

Both application and database health checks passed.

## 8. Application and Database Logs

Container logs were inspected using Docker Compose.

```bash
docker compose -f compose.yaml -f compose.aws.yaml logs --tail=30 app

docker compose -f compose.yaml -f compose.aws.yaml logs --tail=30 db
```

### Application Logs

- Gunicorn application activity was visible.
- Repeated health check requests returned HTTP 200.

### Database Logs

- PostgreSQL startup and readiness messages were visible.
- Database checkpoint activity was recorded.
- Authentication-related messages indicated that the PostgreSQL role root did not exist.

The root-role messages were consistent with a readiness command using an incorrect default database user. The readiness check was repeated using the configured app_user and lostfound database, and PostgreSQL successfully accepted connections.

No database service failure was observed.

## 9. Monitoring Tools and Alternatives

| Tool | Purpose |
|---|---|
| EC2 status checks | Infrastructure and instance availability |
| CloudWatch | Historical CPU and network metrics |
| uptime | System uptime and load |
| free | Memory utilization |
| df | Filesystem capacity |
| Docker Compose ps | Container state and health |
| Docker stats | Container CPU and memory usage |
| Docker Compose logs | Application and database diagnostics |
| HTTP requests | Application availability |
| pg_isready | Database readiness |

Operating system and Docker commands were used to inspect memory and filesystem utilization without installing an additional CloudWatch agent.

No paid monitoring features or additional monitoring resources were enabled.

## 10. Verification Results

| Monitoring Test | Status |
|---|---|
| EC2 status checks | PASS |
| CloudWatch CPU metrics | PASS |
| CloudWatch network metrics | PASS |
| Operating system resource inspection | PASS |
| Docker container monitoring | PASS |
| Application availability | PASS |
| Database readiness | PASS |
| Application and database log inspection | PASS |

## 11. Evidence

Evidence directory: `evidence/milestone-c/operations/`

- `03-ec2-health-checks.png`
- `04a-cloudwatch-cpu.png`
- `04b-cloudwatch-network-in.png`
- `04c-cloudwatch-network-out.png`
- `05-docker-os-monitoring.png`
- `06-application-database-logs.png`

## 12. Limitations and Conclusion

The monitoring results represent a limited observation period under the existing academic workload.

They do not establish maximum application capacity, sustained performance under heavy load or actual monthly resource consumption.

Infrastructure, operating system, container and application monitoring were completed successfully. Both application services were operational and healthy during the inspection.