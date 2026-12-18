# Controlled Failure and Application Recovery

## 1. Project Information

- Project: Campus Lost-and-Found
- Responsible Member: Andrew Gamal
- Related Issue: #13
- Milestone: C
- Test Requirement: T8
- Test Date: December 18, 2026
- Environment: AWS Academy Learner Lab
- Region: us-east-1

## 2. Test Objective

Demonstrate the ability to detect, diagnose and recover from a controlled application service interruption while preserving PostgreSQL availability and persistent application data.

## 3. Failure Scenario

The Flask application container was intentionally stopped while the PostgreSQL container remained operational.

This scenario represents a controlled application service interruption requiring diagnosis and recovery.

The test did not involve deleting application data, stopping the database, terminating the EC2 instance or modifying AWS infrastructure.

## 4. Healthy Baseline

Baseline verification was performed at approximately 20:07:26 UTC.

The following commands were used from the deployment directory:

```bash
docker compose -f compose.yaml -f compose.aws.yaml ps

docker compose -f compose.yaml -f compose.aws.yaml exec -T db pg_isready -U app_user -d lostfound

curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/

curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/search
```

Database records were inspected using:

```bash
docker compose -f compose.yaml -f compose.aws.yaml exec -T db psql -U app_user -d lostfound -c "SELECT id,item_name,image_key FROM reports ORDER BY id;"
```

### Baseline Results

| Component | Actual Result |
|---|---|
| Application container | Healthy |
| Database container | Healthy |
| Homepage | HTTP 200 |
| Search page | HTTP 200 |
| PostgreSQL readiness | Accepting connections |
| Database records | Two existing records |
| Restart policy | unless-stopped |

The existing records were EBS Test Backpack and S3 Test Backpack. The second record contained an S3 image object key.

## 5. Controlled Failure

The application container was intentionally stopped at approximately 20:08:28 UTC.

```bash
FAILURE_START=$(date +%s)

docker compose -f compose.yaml -f compose.aws.yaml stop app

docker compose -f compose.yaml -f compose.aws.yaml ps -a
```

Application availability was inspected using:

```bash
curl --connect-timeout 5 -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/
```

Database readiness was checked independently.

### Observed Results

| Component | Expected Result | Actual Result |
|---|---|---|
| Application container | Stopped | Exited (0) |
| Application endpoint | Unavailable | HTTP 000, curl exit code 7 |
| Database container | Operational | Healthy |
| PostgreSQL readiness | Accepting connections | Accepting connections |

HTTP 000 represents the absence of an HTTP response rather than an HTTP status returned by the application.

The controlled failure was successfully reproduced.

## 6. Failure Diagnosis

Container state and application logs were inspected using:

```bash
docker compose -f compose.yaml -f compose.aws.yaml ps -a

docker compose -f compose.yaml -f compose.aws.yaml logs --tail=30 app
```

The application logs showed:

- Gunicorn receiving a termination signal.
- Worker processes exiting.
- Gunicorn master process shutting down.

The database remained operational throughout the interruption.

The diagnosed cause was the intentional application container shutdown rather than an EC2 infrastructure or PostgreSQL failure.

## 7. Recovery Procedure

The application service was restarted manually:

```bash
docker compose -f compose.yaml -f compose.aws.yaml start app
```

Gunicorn startup was observed at approximately 20:09:17 UTC.

Application availability, database readiness and existing database records were verified again.

```bash
docker compose -f compose.yaml -f compose.aws.yaml ps

curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5000/search

docker compose -f compose.yaml -f compose.aws.yaml exec -T db pg_isready -U app_user -d lostfound

docker compose -f compose.yaml -f compose.aws.yaml exec -T db psql -U app_user -d lostfound -c "SELECT id,item_name,image_key FROM reports ORDER BY id;"
```

Recovery verification was completed at approximately 20:09:39 UTC.

## 8. Recovery Results

| Verification | Expected Result | Actual Result | Status |
|---|---|---|---|
| Application restart | Service running | Running | PASS |
| Search endpoint | HTTP 200 | HTTP 200 | PASS |
| Database availability | Accepting connections | Accepting connections | PASS |
| Existing records | Preserved | Both records retained | PASS |
| S3 image reference | Preserved | Existing object key retained | PASS |
| Final container health | Both healthy | Both healthy | PASS |

The application health status initially indicated that its health check was starting.

A final verification at approximately 20:12:52 UTC confirmed that both containers were healthy and that the homepage and search page returned HTTP 200.

## 9. Recovery Timeline

All timestamps are in UTC.

| Event | Time |
|---|---|
| Healthy baseline verification | 20:07:26 |
| Controlled application shutdown | 20:08:28 |
| Gunicorn startup | 20:09:17 |
| Application and data recovery verification | 20:09:39 |
| Final healthy-state verification | 20:12:52 |

The elapsed time from the controlled shutdown to the initial successful recovery verification was approximately 71 seconds.

This duration includes manual diagnosis, recovery actions and verification. It does not represent an exact measurement of application downtime or container startup time.

## 10. Restart Policy Behavior

The Docker Compose services use the unless-stopped restart policy.

An intentionally stopped container is not automatically restarted by this policy. Therefore, the application required a manual start operation during this test.

The test demonstrates controlled failure diagnosis and manual recovery. Automatic recovery following an unexpected application crash was not tested.

## 11. Evidence

Evidence directory: `evidence/milestone-c/operations/`

- `07-failure-test-baseline.png`
- `08-controlled-application-failure.png`
- `09-application-recovery.png`
- `10-post-recovery-health.png`

## 12. Limitations

- The failure was intentionally introduced rather than caused by an unexpected application crash.
- Database failure and EC2 infrastructure failure were not introduced.
- Automatic crash recovery was not tested.
- Database records and the S3 image reference were verified after recovery, but image rendering was not independently retested.
- Exact application downtime was not continuously measured.

## 13. Conclusion

Test T8 successfully demonstrated controlled application failure, service interruption detection, log-based diagnosis, manual recovery and preservation of existing database records.

The application and PostgreSQL containers returned to a healthy operational state.

**Final Test Status: PASS.**