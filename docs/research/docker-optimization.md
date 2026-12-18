# Docker Image Optimization

Related issue: #12 — AWS Deployment & Docker Optimization

## Implemented Improvements

The application image in the project [Dockerfile](../../Dockerfile)
uses `python:3.13-slim` instead of the full `python:3.13` base image.
The [`.dockerignore`](../../.dockerignore) also excludes documentation,
evidence, tests, local data, and secrets from the build context.

The application runs as the dedicated non-root `app` user (UID 10001).
The image installs only the pinned Python dependencies and uses
`--no-cache-dir` so pip's download cache is not retained in the image.

## Image Size Comparison

The comparison used the same application source, requirements, Docker
instructions, and non-root user for both images. The only difference was
the Python base image: `python:3.13` for the baseline and
`python:3.13-slim` for the optimized image.

| Configuration | Base image | Docker image size |
|---|---|---:|
| Baseline | `python:3.13` | 1,652,365,485 bytes (1,575.8 MiB) |
| Optimized | `python:3.13-slim` | 202,784,652 bytes (193.4 MiB) |
| Difference | | 1,449,580,833 bytes (1,382.4 MiB), 87.7% smaller |

Measurements were taken on 17 December 2026 using Docker Engine 29.9.3
on Linux/amd64 through Docker Desktop on Windows 11 Pro. The base image
digests used were:

- `python:3.13`: `sha256:80f8a540be36b8fb1251fea043e42ce01539c45232e5d7b032d79f9b0dcb3efc`
- `python:3.13-slim`: `sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7`

Docker's `.Size` value is the image's reported uncompressed size; it is
not a measurement of compressed registry download size or running memory.
Build time was not compared because the baseline required a large base
image pull and the result would depend on network/cache conditions.

## Runtime Verification

The optimized image was started on the Compose network alongside the
running PostgreSQL service:

- Home route: HTTP 200.
- Database-backed search route: HTTP 200.
- Runtime identity: `uid=10001(app) gid=10001(app)`.

The temporary benchmark container and its host port mapping were removed
after testing. The normal Compose application and database services
remained running.

## Reproducing the Comparison

Run these commands from the repository root in Windows PowerShell. The
baseline Dockerfile is generated temporarily from the production
Dockerfile, changing only the base-image line:

```powershell
$baseline = [System.IO.File]::ReadAllText((Resolve-Path Dockerfile))
$baseline = $baseline.Replace(
    "FROM python:3.13-slim",
    "FROM python:3.13"
)
$baselinePath = Join-Path (Get-Location).Path "Dockerfile.optimization-baseline"
[System.IO.File]::WriteAllText(
    $baselinePath,
    $baseline,
    [System.Text.Encoding]::ASCII
)

docker build -t campus-lost-found-benchmark:optimized -f Dockerfile .
docker build -t campus-lost-and-found-benchmark:full-base `
    -f Dockerfile.optimization-baseline .

$optimizedBytes = [double](docker image inspect `
    campus-lost-found-benchmark:optimized --format '{{.Size}}')
$baselineBytes = [double](docker image inspect `
    campus-lost-and-found-benchmark:full-base --format '{{.Size}}')

Write-Output "Baseline bytes: $baselineBytes"
Write-Output "Optimized bytes: $optimizedBytes"
Write-Output ("Reduction: {0:N1}%" -f (
    ($baselineBytes - $optimizedBytes) / $baselineBytes * 100
))

Remove-Item -LiteralPath $baselinePath
```

The non-root setting can be checked in a running Compose app container:

```powershell
docker compose exec -T app id
```

## Final AWS Deployment Verification — Milestone C

The optimized application was successfully built and deployed on Amazon EC2 on 18 December 2026.

### Final Build Environment

| Component | Configuration |
|---|---|
| EC2 instance type | t3.small |
| Operating system | Amazon Linux 2023 |
| Docker Engine | 25.0.14 |
| Docker Compose | v2.29.7 |
| Repository commit | a57105de8a0c0c62a5488ea143a8426c8804ede8 |
| Application base image | python:3.13-slim |
| Build method | Clean repository export and build with --no-cache |

### Final AWS Build Results

| Metric | Actual Result |
|---|---|
| Build status | PASS |
| Completed build steps | 12/12 |
| Reported build duration | 7.8 seconds |
| Final application image size | 160,655,286 bytes |
| Final application image size in MiB | 153.21 MiB |
| Application container health | Healthy |
| Database container health | Healthy |

The application was rebuilt from a clean repository archive whose SHA256 checksum was verified after transfer to EC2.

The new image was successfully deployed using the existing Compose project, EBS-backed PostgreSQL data directory, and named uploads volume.

### Final Runtime Verification

| Verification | Actual Result | Status |
|---|---|---|
| Non-root application user | UID/GID 10001 | PASS |
| Flask debug mode | Disabled | PASS |
| AWS authentication | Instance IAM role | PASS |
| Home route | HTTP 200 | PASS |
| Report route | HTTP 200 | PASS |
| Search route | HTTP 200 | PASS |
| PostgreSQL connectivity | Accepting connections | PASS |
| EBS-backed database storage | Correct bind mount | PASS |
| Existing records after recreation | 2/2 preserved | PASS |
| Existing S3 image retrieval | Image displayed | PASS |
| New Lost and Found reports | Created and retrieved | PASS |
| Final database records | 4 records | PASS |
| Final S3 report images | 2 objects | PASS |

### Engineering Benefits and Trade-offs

The slim Python base image reduces the application image footprint compared with the full Python base image, as demonstrated by the controlled local experiment.

Running the application as a dedicated non-root user reduces the privileges available to the application process inside the container. However, this does not eliminate application vulnerabilities or replace network security and IAM controls.

The `.dockerignore` configuration excludes unnecessary development files and sensitive configuration from the build context. Pinned direct dependencies and installation without pip's download cache also support a smaller and more controlled application image.

A slim base image may require additional system packages if future dependencies need native libraries or compilation tools.

### Limitations

The original measured reduction of 87.7% applies only to the controlled local comparison performed on 17 December 2026.

The final EC2 image size of 153.21 MiB is a separate deployment measurement. The AWS build used a different Docker environment and updated application dependencies, including Boto3. Therefore, it must not be directly compared with the original baseline to calculate a new optimization percentage.

The reported AWS build duration of 7.8 seconds represents one build execution and does not establish a measured deployment speed improvement. The base image was already available locally.

Compressed registry transfer size, comparative memory consumption, CPU performance, and production workload performance were not measured in the optimization experiment.

### Supporting Evidence

- [Controlled local experiment results](experiment-results.md)
- [Clean application build](../../evidence/milestone-c/docker-deployment/04-clean-application-build.png)
- [Clean redeployment and persistence](../../evidence/milestone-c/docker-deployment/05-clean-redeployment-and-persistence.png)
- [Post-redeployment integration](../../evidence/milestone-c/docker-deployment/06-post-redeployment-integration.png)
- [Final application workflow](../../evidence/milestone-c/docker-deployment/08-final-application-workflow.png)
- [Final database and S3 verification](../../evidence/milestone-c/docker-deployment/09-final-database-and-s3-verification.png)

## Conclusion

The project successfully implemented and verified two container improvements: a smaller Python base image and non-root application execution.

The controlled local experiment demonstrated an 87.7% reduction in image size, while the final AWS deployment confirmed that the optimized application supported PostgreSQL integration, EBS-backed persistence, S3 image storage, and the required Lost and Found workflows.
