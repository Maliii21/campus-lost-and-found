# Docker Compose Troubleshooting

Related issue: #12 — AWS Deployment & Docker Optimization

Run the commands below from the repository root in Windows PowerShell.
Docker Desktop must be running with the Linux container engine enabled.

## Start the Application

Create `.env` from the template once, then set private values for
`SECRET_KEY` and `POSTGRES_PASSWORD`. Do not commit `.env`.

```powershell
Copy-Item .env.example .env
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Open `http://localhost:5000/`. If `APP_PORT` is changed in `.env`, use
that port instead.

## Inspect Services and Logs

```powershell
docker compose ps
docker compose logs --tail=100 app db
docker compose exec -T db pg_isready -U app_user -d lostfound
docker compose exec -T app id
```

The application should show as healthy, PostgreSQL should report that it
is accepting connections, and the application identity should be the
non-root `app` user.

## Common Problems

### Docker Engine is unavailable

Start Docker Desktop and wait for its engine to finish starting, then
retry `docker compose ps`.

### Compose reports a missing secret

Check that `.env` exists and that `SECRET_KEY` and
`POSTGRES_PASSWORD` are set. Keep their values private; do not paste them
into issue comments or logs.

### Port 5000 is already in use

Set `APP_PORT` to an available local port in `.env`, for example `5001`,
then apply the change:

```powershell
docker compose up -d
```

### The app cannot connect to PostgreSQL

Check both services and their logs. Inside Compose, the app must use
`DB_HOST=db` and `DB_PORT=5432`; `localhost` inside the app container
would refer to the app container itself.

```powershell
docker compose ps
docker compose logs --tail=100 app db
docker compose exec -T db pg_isready -U app_user -d lostfound
```

Compose starts the app only after the database health check succeeds.
Do not publish PostgreSQL's port to the host.

### A change to the Dockerfile is not appearing

Rebuild and recreate the app service:

```powershell
docker compose up --build -d app
docker compose logs --tail=100 app
```

## Restart and Data Safety

Restart a service without removing its data:

```powershell
docker compose restart app
docker compose restart db
```

Stop and remove the containers while retaining the named database and
upload volumes:

```powershell
docker compose down
```

Do not run `docker compose down --volumes` unless deletion of all
Compose-managed database and upload data is intended. Local Docker
volumes are not an Amazon EBS backup.

## Verified Local Setup

The Dockerfile and Compose stack were built and tested locally on
17 December 2026. Both services reported healthy. A synthetic report
was submitted, retrieved through search, and remained searchable after
the PostgreSQL container was recreated with its volume retained. The
isolated test stack and its temporary volumes were removed afterward.
The app service was stopped and started; it returned healthy and its
home and database-backed search routes returned HTTP 200. The terminal
output is saved in
[`service-restart-recovery-2026-12-17.log`](../../evidence/milestone-c/docker-recovery/service-restart-recovery-2026-12-17.log).
The optimized-image comparison is documented in
[Docker Image Optimization](../research/docker-optimization.md).

## AWS EC2 Troubleshooting — Milestone C

The AWS deployment was verified on 18 December 2026 using Amazon Linux 2023, Docker Engine 25.0.14, and Docker Compose v2.29.7.

### AWS Compose Commands

Run the following commands through SSH from the active deployment directory:

```bash
cd ~/campus-maryam-verification

dc() {
    docker compose -p campus-lost-and-found \
        -f compose.yaml -f compose.aws.yaml "$@"
}

dc ps
dc logs --tail=100 app db
```

The explicit project name preserves the existing Compose project and its named uploads volume when deploying from a different directory.

### Compose Reports That Services Are Not Running

After the clean redeployment, Compose initially reported that the app and database services were not running, although all application routes returned HTTP 200.

The cause was an omitted project name. Compose inferred the project name from the new directory instead of using the existing `campus-lost-and-found` project.

The issue was resolved by explicitly specifying `-p campus-lost-and-found`. No container restart or rebuild was required.

### EBS Mount Verification

Before starting or recreating containers, verify that the EBS filesystem is mounted:

```bash
findmnt /mnt/ebs-data
mountpoint -q /mnt/ebs-data && echo "EBS mount: PASS"
sudo stat -c '%u:%g %a %n' /mnt/ebs-data/postgres
```

The PostgreSQL data directory must use the EBS-backed bind mount:

- Host: `/mnt/ebs-data/postgres`
- Container: `/var/lib/postgresql/data`
- Ownership: UID 999, GID 999
- Permissions: 700

If the mount is missing, do not start the database. Coordinate with the storage owner to restore the correct mount.

### Database Connectivity

```bash
dc ps
dc exec -T db pg_isready -U app_user -d lostfound
dc logs --tail=100 db
```

The application communicates with PostgreSQL using the internal Compose service name `db` and port `5432`.

PostgreSQL must not publish its port to the EC2 host.

A historical PostgreSQL log entry reported that the role `root` did not exist. The explicit readiness check using `app_user` succeeded. The exact source of the historical log entry was not independently established.

### S3 Image Access

Verify that the application uses the EC2 IAM role:

```bash
dc exec -T app python -c "import boto3; print(boto3.Session().get_credentials().method)"
```

Expected result:

```text
iam-role
```

If image uploads or retrieval fail, check the application logs, configured bucket, AWS region, object prefix, and instance-role permissions.

Do not store permanent AWS access keys in the application image or repository. Private images are retrieved using temporary presigned URLs.

### Service Restart and Recovery

```bash
dc restart app
dc ps
dc logs --tail=50 app
curl -I http://localhost:5000/
```

For a controlled container recreation, first verify the EBS mount and coordinate temporary downtime with the team:

```bash
mountpoint -q /mnt/ebs-data &&
dc up -d --no-build --force-recreate --wait --wait-timeout 120
```

Do not use `down --volumes` during routine deployment or troubleshooting. Preserve the existing EBS data directory and named uploads volume.

### Verified AWS Results

The clean redeployment and subsequent verification confirmed:

- Both application and database containers were healthy.
- PostgreSQL accepted connections.
- The database used the EBS-backed bind mount.
- PostgreSQL had no published host port.
- The application ran as non-root UID 10001.
- Flask debug mode was disabled.
- AWS authentication used the instance IAM role.
- Home, report, and search routes returned HTTP 200.
- Both existing database records survived container recreation.
- The existing S3 image remained visible after redeployment.
- New Lost and Found reports were successfully created and retrieved.
- Four database records and two S3 report images were verified.

The controlled application failure and recovery test is documented separately in [Failure Recovery](failure-recovery.md).

### Supporting Evidence

See [AWS deployment evidence](../../evidence/milestone-c/docker-deployment/) for the clean build, container recreation, runtime verification, application workflows, and database and S3 integration results.
