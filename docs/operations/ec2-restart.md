# EC2 Stop/Start Procedure

Related issue: #10 | Owner: Catherine Adel (coordinated with Omar, Mohamed, Mahmoud)

## 1. Why the IP changes

The instance uses an auto-assigned public IPv4 (no Elastic IP) to avoid idle-address charges. A stop/start
releases the address and assigns a new one. Reboot (not stop) keeps it.

## 2. Procedure

1. Announce the test in the team channel (Omar: EBS/data, Mohamed: Compose, Mahmoud: verification).
2. Before stopping, record a known report ID/record in the app (Mahmoud).
3. Stop: `aws ec2 stop-instances --instance-ids <i-...>` and wait: `aws ec2 wait instance-stopped --instance-ids <i-...>`
4. Start: `aws ec2 start-instances --instance-ids <i-...>`; wait: `aws ec2 wait instance-status-ok --instance-ids <i-...>`
5. Get the new endpoint: `scripts/aws/get-public-ip.sh`
6. If Compose does not auto-start: SSH in and run `docker compose up -d` (restart policies should bring it back).
7. Verify: `curl -s -o /dev/null -w "%{http_code}\n" http://<NEW_IP>:5000/` -> expect 200; confirm the earlier record still exists (persistence - Omar/Mahmoud).
8. Update the application endpoint in the docs and tell the team. If your own IP changed, update the SSH rule too.

## 3. Limitations

- New public IP each time; bookmarks and test scripts must use the new one.
- Lab session expiry stops instances automatically; check status before every demo.
- `<add real observations from the actual test>`

## 4. Results

| Step | Expected | Actual | Status |
|---|---|---|---|
| Status checks after start | 2/2 | `<>` | `<>` |
| App reachable at new IP | HTTP 200 | `<>` | `<>` |
| Data persisted | record still present | `<>` | `<>` |
