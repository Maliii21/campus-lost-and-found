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

EC2 deployment, EBS mounting, S3 access, and recovery procedures remain
dependent on coordination with the AWS infrastructure and storage
owners.
