# EC2 Stop/Start Procedure

Related issue: #10
Owner: Catherine Adel
Final infrastructure reproduction: Omar Ali
Final recovery validation: Maryam Elhabal

## 1. Why the public IP changes

The EC2 instance uses an auto-assigned public IPv4 address without an Elastic IP.

Stopping and starting the instance releases the previous public address and assigns a new one.

The instance ID and private IPv4 address remain unchanged.

## 2. Procedure

1. Coordinate the test with the team before stopping the server.
2. Record application health, database records and EBS mount status.
3. Stop the EC2 instance using the AWS Console or AWS CLI.
4. Wait until the instance state becomes Stopped.
5. Start the same instance and wait for its status checks.
6. Retrieve the new public IPv4 address using scripts/aws/get-public-ip.sh or the AWS Console.
7. Verify application reachability from the authorized client.
8. Connect through SSH and verify automatic recovery before manually starting any service.
9. Confirm that existing database records remain available.
10. Share the updated application endpoint with the team.

Do not terminate the instance or detach the EBS data volume.

## 3. Recovery verification commands

Run on the EC2 instance:

    uptime
    systemctl is-active docker
    findmnt /mnt/ebs-data
    cd ~/campus-lost-and-found
    docker compose -f compose.yaml -f compose.aws.yaml ps
    docker compose -f compose.yaml -f compose.aws.yaml exec -T db pg_isready
    docker compose -f compose.yaml -f compose.aws.yaml exec -T db psql -U app_user -d lostfound -c "SELECT id, item_name, image_key FROM reports ORDER BY id;"

If automatic recovery fails, inspect the EBS mount, Docker service and container logs before attempting manual recovery.

Only after confirming the correct EBS mount, use:

    docker compose -f compose.yaml -f compose.aws.yaml up -d

## 4. Actual stop/start test

Date: 2026-12-18
Instance: i-072e45bbff88917e8

Both application and database containers were running before the test.

| Check | Expected | Actual | Status |
|---|---|---|---|
| Before restart | Both containers healthy | Both healthy | PASS |
| Instance stop | Stopped | Stopped | PASS |
| Instance start | Running | Running | PASS |
| Public IPv4 | New address | Address changed | PASS |
| Private IPv4 | Unchanged | 10.0.1.45 | PASS |
| Application reachability | HTTP 200 | HTTP 200 | PASS |
| Docker startup | Automatic | Active | PASS |
| EBS mount | Automatic | ext4, read/write | PASS |
| Application container | Healthy | Healthy | PASS |
| Database container | Healthy | Healthy | PASS |
| Database readiness | Accepting connections | Accepting connections | PASS |
| Data persistence | Existing records retained | Both records retained | PASS |

Application response time after restart: 0.580634 seconds.

Recovery verification time: 18:58:52 UTC.

Server uptime at verification: approximately five minutes.

Preserved database records:

| ID | Item name | Image key |
|---|---|---|
| 1 | EBS Test Backpack | None |
| 2 | S3 Test Backpack | Existing S3 object key retained |

No manual Docker or container startup was required.

Overall automatic recovery result: PASS.

## 5. Limitations

- The public IPv4 address may change after every stop/start.
- Bookmarks and test commands must use the current endpoint.
- AWS Academy session and credit limits apply.
- SSH and application access remain restricted to authorized source addresses.
- S3 image rendering was not separately tested after this restart; the database image key was verified.
- The final console status-check count was not captured in the supplied text output.

## 6. Evidence

- evidence/milestone-c/networking/16-before-ec2-restart.png
- evidence/milestone-c/networking/17-ec2-stopped.png
- evidence/milestone-c/networking/18-ec2-started.png
- evidence/milestone-c/networking/19-application-reachability-after-restart.png
- evidence/milestone-c/networking/20-automatic-recovery-verification.png
