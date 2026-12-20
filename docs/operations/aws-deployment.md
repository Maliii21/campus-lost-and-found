# AWS Deployment Guide

**Project:** Campus Lost-and-Found
**Related Issue:** #12 — AWS Deployment & Docker Optimization
**Prepared by:** Mohamed Ibrahim
**Verification Date:** 18 December 2026

## 1. Purpose

This guide documents the deployment of the Flask application and PostgreSQL database on Amazon EC2 using Docker Compose, EBS-backed database storage, and private Amazon S3 image storage.

The deployment uses the existing authorized AWS Academy Learner Lab infrastructure.

## 2. Prerequisites

- Running EC2 t3.small instance with Amazon Linux 2023.
- Authorized SSH access to the EC2 instance.
- Docker Engine and Docker Compose installed.
- Access to the project GitHub repository.
- Attached and mounted EBS data volume.
- Configured private S3 bucket.
- EC2 instance profile with the required S3 permissions.
- Security group allowing authorized SSH and application access.

The verified environment used Docker Engine 25.0.14 and Docker Compose v2.29.7.

Infrastructure preparation is documented in the existing AWS configuration and storage documentation.

## 3. Deployment Architecture

| Component | Configuration |
|---|---|
| Application | Flask with Gunicorn |
| Application base image | python:3.13-slim |
| Database | PostgreSQL 16 |
| Container orchestration | Docker Compose |
| Compose project | campus-lost-and-found |
| Application host port | 5000 |
| Database internal port | 5432 |
| Database hostname | db |
| Persistent database storage | Amazon EBS |
| Report image storage | Private Amazon S3 |
| AWS authentication | EC2 instance IAM role |

Only the application port is published to the EC2 host. PostgreSQL communicates with the application through the internal Compose network.

## 4. Repository Preparation

Obtain the repository using authorized GitHub access.

Run the following commands in Windows PowerShell:

```powershell
git clone https://github.com/Maliii21/campus-lost-and-found.git
Set-Location campus-lost-and-found
git rev-parse HEAD
```

If an authorized and updated repository clone already exists, use that clone instead.

The verified clean deployment used commit:

`a57105de8a0c0c62a5488ea143a8426c8804ede8`

Export the committed repository files:

```powershell
$Archive = Join-Path $env:TEMP "campus-deployment.zip"

git archive --format=zip --output="$Archive" HEAD

Get-FileHash $Archive -Algorithm SHA256
```

Using `git archive` excludes uncommitted local files and Git metadata.

Transfer the archive to EC2:

```powershell
$EC2_IP = Read-Host "Current EC2 public IPv4 address"
$KeyPath = Read-Host "Path to authorized SSH private key"

scp -i "$KeyPath" "$Archive" "ec2-user@${EC2_IP}:/home/ec2-user/campus-deployment.zip"

ssh -i "$KeyPath" ec2-user@$EC2_IP
```

The EC2 public IP address may change after an instance stop and start.

## 5. Clean Source Preparation

On EC2, verify the archive checksum:

```bash
cd ~
sha256sum campus-deployment.zip
```

Compare the result with the SHA256 checksum generated locally. Do not continue if the checksums differ.

Extract the archive into a new directory that does not already exist:

```bash
mkdir ~/campus-deployment &&
python3 -m zipfile -e ~/campus-deployment.zip ~/campus-deployment &&
cd ~/campus-deployment
```

The actual verified deployment directory was `~/campus-clean-deployment`.

Retain the previous deployment directory until the new deployment has been verified.

## 6. Environment Configuration

For an initial deployment, create a private environment file:

```bash
umask 077
cp -n .env.example .env
chmod 600 .env
nano .env
```

Configure the following variables:

| Variable | Configuration |
|---|---|
| SECRET_KEY | Secure private random value |
| POSTGRES_PASSWORD | Secure private database password |
| POSTGRES_DB | lostfound |
| POSTGRES_USER | app_user |
| DB_HOST | db |
| DB_PORT | 5432 |
| APP_PORT | 5000 |
| AWS_DEFAULT_REGION | us-east-1 |
| S3_BUCKET_NAME | Existing authorized project bucket |
| S3_OBJECT_PREFIX | reports/ |
| S3_PRESIGNED_URL_EXPIRATION | 300 |
| MAX_UPLOAD_SIZE_MB | 5 |
| ALLOWED_IMAGE_EXTENSIONS | jpg,jpeg,png,webp |
| LOCAL_UPLOAD_PATH | /app/local-data/uploads |

For an existing deployment, preserve the current environment configuration and database credentials instead of generating new values.

For subsequent redeployments, copy the environment file from the currently active deployment directory into the newly extracted deployment directory.

Run the following commands from the new deployment directory:

```bash
read -r -p "Active deployment directory (absolute path): " ACTIVE_DIR
install -m 600 "$ACTIVE_DIR/.env" .env
```

At the time of final verification, the active deployment directory was `/home/ec2-user/campus-maryam-verification`.

Preserve the existing database credentials and application configuration.

Never commit `.env`, SSH private keys, AWS credentials, or secret values to the repository.

The application obtains temporary AWS credentials through the EC2 instance role.

## 7. EBS Storage Verification

Before starting or recreating containers, verify the mounted EBS filesystem:

```bash
findmnt /mnt/ebs-data

mountpoint -q /mnt/ebs-data && echo "EBS mount: PASS"

sudo stat -c '%u:%g %a %n' /mnt/ebs-data/postgres
```

Expected PostgreSQL directory ownership and permissions:

```text
999:999 700 /mnt/ebs-data/postgres
```

The AWS Compose override configures the following bind mount:

```text
/mnt/ebs-data/postgres -> /var/lib/postgresql/data
```

The base Compose configuration uses a named database volume for local development. The AWS override replaces that database storage with the EBS-backed bind mount.

The AWS override also disables automatic creation of the bind-mount source directory.

The configured Docker systemd mount dependency provides an additional startup safeguard.

Do not start the database if the required EBS filesystem is not mounted. Do not format or reinitialize an existing data volume.

## 8. Compose Configuration

Run the remaining commands from the selected deployment directory.

Define a helper function to ensure consistent project naming:

```bash
dc() {
    docker compose -p campus-lost-and-found \
        -f compose.yaml -f compose.aws.yaml "$@"
}
```

Validate the configuration without displaying environment secrets:

```bash
dc config --quiet
```

The explicit project name ensures that deployments from different directories continue using the same Compose project and named uploads volume.

## 9. Build the Application

```bash
mountpoint -q /mnt/ebs-data &&
dc config --quiet &&
dc build --no-cache app
```

Inspect the resulting image:

```bash
docker image inspect campus-lost-and-found-app \
    --format 'Image ID: {{.Id}} | Size: {{.Size}} bytes'
```

The verified clean build completed successfully in 7.8 seconds and produced an application image of 160,655,286 bytes (153.21 MiB).

These values represent the observed AWS build, not a comparative performance benchmark.

## 10. Start the Application

For an initial deployment:

```bash
mountpoint -q /mnt/ebs-data &&
dc up -d --no-build --wait --wait-timeout 120
```

Verify both services:

```bash
dc ps
dc logs --tail=50 app db
```

Both the application and PostgreSQL containers should report healthy.

Open the application using the current EC2 public IPv4 address and port 5000 from an authorized network.

## Bonus MCP Deployment

Configure these additional values in `.env`:

```text
OPENAI_API_KEY=<model-provider-key>
OPENAI_MODEL=gpt-4o-mini
MCP_AGENT_TOKEN=<random-write-token>
MCP_READ_TOKEN=<random-read-token>
MCP_WRITE_TOKEN=<random-write-token>
MCP_URL=http://mcp:8765/mcp
MCP_RESOURCE_URL=https://mcp.example.edu/mcp
MCP_DOMAIN=mcp.example.edu
```

Point `MCP_DOMAIN` to the EC2 public IPv4 address with an A record, open TCP 80 and 443 in the security group, and keep PostgreSQL and MCP ports unpublished.

Use the AWS, bonus, and application Compose files together:

```bash
docker compose -p campus-lost-and-found \
  -f compose.yaml -f compose.aws.yaml -f compose.bonus.yaml \
  config --quiet

docker compose -p campus-lost-and-found \
  -f compose.yaml -f compose.aws.yaml -f compose.bonus.yaml \
  up --build -d

docker compose -p campus-lost-and-found \
  -f compose.yaml -f compose.aws.yaml -f compose.bonus.yaml \
  ps
```

Caddy serves the Flask application and proxies `/mcp` to the internal MCP container. Verify HTTPS and authentication:

```bash
curl -i https://mcp.example.edu/mcp
curl -i https://mcp.example.edu/mcp \
  -H "Authorization: Bearer <MCP_READ_TOKEN>" \
  -H "Accept: application/json, text/event-stream" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

## 11. Clean Redeployment and Data Preservation

Coordinate temporary downtime with the team before recreating the running containers.

Before building a replacement image, retain the existing application image for rollback:

```bash
APP_ID=$(dc ps -q app)

OLD_IMAGE=$(docker inspect "$APP_ID" --format '{{.Image}}')

docker tag "$OLD_IMAGE" campus-lost-and-found-app:pre-clean-rollback
```

Prepare the clean repository directory, preserve the existing `.env`, and build the new application image as described above.

From the new deployment directory, define the same `dc` helper function and run:

```bash
mountpoint -q /mnt/ebs-data &&
dc config --quiet &&
dc up -d --no-build --force-recreate --wait --wait-timeout 120
```

Verify the active deployment:

```bash
dc ps
docker compose ls

APP_ID=$(dc ps -q app)

docker inspect "$APP_ID" --format 'Running image: {{.Image}}'
```

The existing EBS-backed PostgreSQL directory and named uploads volume must be retained.

Do not use `docker compose down --volumes` during routine redeployment.

If the new application fails, retain the database and storage configuration. Coordinate rollback with the team using the previous deployment directory and retained application image.

The rollback image was retained during the verified deployment, but rollback execution was not required or tested.

## 12. Post-Deployment Verification

### Container and Database Integration

```bash
dc ps

DB_ID=$(dc ps -q db)

docker inspect "$DB_ID" \
    --format '{{range .Mounts}}{{println .Source "->" .Destination}}{{end}}'

docker inspect "$DB_ID" \
    --format 'Database port bindings: {{json .HostConfig.PortBindings}}'

dc exec -T db pg_isready -U app_user -d lostfound

dc exec -T app id
```

Expected results:

- Both containers are healthy.
- PostgreSQL accepts connections.
- PostgreSQL uses the EBS-backed bind mount.
- Database host port bindings are empty.
- The application runs as UID/GID 10001.

### HTTP Reachability

```bash
for route in / /report /search; do
    curl -s -o /dev/null \
        -w "$route: HTTP %{http_code}\n" \
        "http://localhost:5000$route"
done
```

All three routes should return HTTP 200.

### Runtime Configuration

```bash
dc exec -T app python -c "from app import create_app; import boto3; app=create_app(); print('Flask debug:', app.debug); print('AWS credential method:', boto3.Session().get_credentials().method)"
```

Expected results:

```text
Flask debug: False
AWS credential method: iam-role
```

### Database Records

```bash
dc exec -T db psql -U app_user -d lostfound \
    -c "SELECT id, item_name, report_type, image_key FROM reports ORDER BY id;"
```

Compare existing records before and after recreation to verify persistence.

### S3 Integration

```bash
dc exec -T app python - <<'PY'
from app import create_app
from app.storage import s3_client

app = create_app()

with app.app_context():
    response = s3_client().list_objects_v2(
        Bucket=app.config["S3_BUCKET_NAME"],
        Prefix=app.config["S3_OBJECT_PREFIX"]
    )

    for obj in response.get("Contents", []):
        print(obj["Key"], obj["Size"], "bytes")
PY
```

Verify that the image keys stored in PostgreSQL correspond to existing S3 objects.

Use the application search page to confirm that private images are displayed through temporary presigned URLs.

## 13. Application Workflow Verification — T1

Create two synthetic reports using the deployed application:

| Test report | Type | Image |
|---|---|---|
| Final Test Black Backpack | Lost | JPG image |
| Final Test Blue Notebook | Found | No image |

Search for `Final Test` and verify that both reports appear with the correct information.

The verified test successfully created and retrieved both reports, displayed the uploaded image, and confirmed the corresponding database records and S3 object.

**Result: PASS.**

## 14. Container Integration Verification — T2

| Verification | Actual result | Status |
|---|---|---|
| Application container | Healthy | PASS |
| PostgreSQL container | Healthy | PASS |
| Internal database connectivity | Accepting connections | PASS |
| Database host port bindings | Empty | PASS |
| EBS-backed storage | Correct bind mount | PASS |
| Application runtime user | UID/GID 10001 | PASS |
| Flask debug mode | False | PASS |
| AWS credential method | iam-role | PASS |
| Home, report, and search routes | HTTP 200 | PASS |

**Result: PASS.**

## 15. Verified Clean Deployment Results

The clean repository archive was transferred and verified using SHA256 before extraction.

The application image was rebuilt and both containers were recreated on 18 December 2026.

| Verification | Actual result |
|---|---|
| Clean application build | PASS |
| Clean redeployment | PASS |
| New application image | Running |
| Existing database records | 2/2 preserved |
| Existing S3 image | Successfully displayed |
| New Lost and Found reports | Successfully created and retrieved |
| Final database records | 4 |
| Final S3 report images | 2 |
| Application and database health | Healthy |

The deployment reused the existing EC2 instance, EBS volume, S3 bucket, and Compose uploads volume.

No additional AWS infrastructure was provisioned for the clean redeployment.

## 16. Restart and Troubleshooting

For a controlled application restart:

```bash
dc restart app
dc ps
dc logs --tail=50 app
```

Allow the application health check to complete before confirming recovery.

For troubleshooting and recovery procedures, refer to:

- [Docker Troubleshooting](docker-troubleshooting.md)
- [EC2 Restart](ec2-restart.md)
- [Failure Recovery](failure-recovery.md)
- [Backup and Restore](backup-restore.md)

Always verify the EBS mount before database startup or container recreation.

## 17. Independent Reproduction

**Independent verifier:** Maryam Elhabal
**Date:** 18 December 2026
**Repository revision:** a57105de8a0c0c62a5488ea143a8426c8804ede8
**Result:** PASS

The deployment procedure was independently reproduced by another team member using the documented deployment guide, a separate repository workspace, and the existing authorized AWS environment.

A new repository archive was exported, transferred to EC2, and verified using SHA256. All 20 application and deployment source files matched the previous deployment after line-ending normalization.

The application was rebuilt and deployed from a separate directory:

`/home/ec2-user/campus-maryam-verification`

### Verification Results

| Verification | Actual Result | Status |
|---|---|---|
| Repository archive transfer | SHA256 verified | PASS |
| Source comparison | 20/20 files matched | PASS |
| Environment file permissions | 600 | PASS |
| EBS mount verification | Mounted, read/write | PASS |
| Compose configuration | Valid | PASS |
| Independent application build | 12/12 steps completed | PASS |
| Build duration | 6.9 seconds | PASS |
| Application image size | 160,656,554 bytes | PASS |
| Container recreation | Both containers healthy | PASS |
| Existing database records | 4/4 preserved | PASS |
| PostgreSQL connectivity | Accepting connections | PASS |
| Application runtime user | UID/GID 10001 | PASS |
| Home, report, and search routes | HTTP 200 | PASS |
| AWS authentication | Instance IAM role | PASS |
| Existing Lost and Found reports | Successfully retrieved | PASS |
| Existing report image | Successfully displayed | PASS |

The reproduction used the same physical workstation and AWS infrastructure but a separate repository workspace, independently exported source archive, and clean server deployment directory.

The archive checksum differed from the original deployment archive. The exact reason was not established, but all 20 relevant source files matched after line-ending normalization.

The previous deployment directory and application image were retained for rollback. No additional AWS infrastructure was provisioned, and no persistent data was deleted.

The active deployment directory is now `~/campus-maryam-verification`. Use this directory for subsequent operational commands.

The verification demonstrates reproducibility within the existing project environment. Cross-machine portability and rollback execution were not tested.

**Evidence:** [Independent redeployment verification](../../evidence/milestone-c/docker-deployment/10-independent-redeployment-verification.png).

## 18. Supporting Evidence

All final deployment screenshots are stored in the [Docker deployment evidence directory](../../evidence/milestone-c/docker-deployment/).

| Evidence | Description |
|---|---|
| 01-aws-deployment-verification.png | AWS environment and service verification |
| 02-container-integration-verification.png | Initial container integration |
| 03-runtime-configuration-and-logs.png | Runtime configuration and logs |
| 04-clean-application-build.png | Clean application image build |
| 05-clean-redeployment-and-persistence.png | Container recreation and preserved records |
| 06-post-redeployment-integration.png | Final container integration |
| 07-s3-image-after-redeployment.png | Existing S3 image retrieval |
| 08-final-application-workflow.png | Lost and Found workflow verification |
| 09-final-database-and-s3-verification.png | Final PostgreSQL records and S3 objects |
| 10-independent-redeployment-verification.png | Independent deployment verification by Maryam Elhabal |

The measured Docker optimization experiment is documented in [Docker Image Optimization](../research/docker-optimization.md).