# Local Docker Compose Setup

This guide starts the Flask application and PostgreSQL in separate
Docker containers on a local Windows development machine.

## Prerequisites

- Docker Desktop with the Linux container engine running.
- Docker Compose v2 (`docker compose`).
- Python, only if using it to generate local secret values.

Run all PowerShell commands from the repository root.

## Configure Local Secrets

Create a local environment file from the template:

```powershell
Copy-Item .env.example .env
```

Generate two different random values:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
python -c "import secrets; print(secrets.token_hex(32))"
```

Put one value in `SECRET_KEY` and the other in
`POSTGRES_PASSWORD` in `.env`. Keep the file private; `.env` is ignored
by Git. Never use real credentials in screenshots or evidence.

## Build and Start

```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Wait until both `app` and `db` show healthy. Open
`http://localhost:5000/` (or the value of `APP_PORT` in `.env`).
PostgreSQL is available to the app through the internal Compose network
as `db:5432`; its port is not published to the host.

## Verify the Workflow

Use the reporting page to submit a synthetic lost or found item, then
find it using the search page. The local verification results are
recorded in [Milestone B Testing Results](../../tests/milestone-b-results.md).

Useful service checks:

```powershell
docker compose ps
docker compose exec -T db pg_isready -U app_user -d lostfound
docker compose exec -T app id
docker compose logs --tail=100 app db
```

## Restart and Preserve Local Data

Restart the app service and verify it becomes healthy:

```powershell
docker compose restart app
docker compose ps
```

Recreate PostgreSQL without deleting its volume:

```powershell
docker compose up -d --force-recreate db
docker compose ps
```

Verify the previously submitted synthetic report is still searchable.
`docker compose down` stops and removes containers but retains named
volumes. Do not use `docker compose down --volumes` unless deletion of
the local database and uploaded files is intentional.

The local named volume is not an Amazon EBS backup. EBS mounting and
EC2 deployment use separate procedures and require the approved AWS
configuration.

For common startup and connection errors, see
[Docker Compose Troubleshooting](docker-troubleshooting.md).
