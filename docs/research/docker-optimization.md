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

## Limitations

This is a local image-size comparison, not an EC2 deployment benchmark.
It does not verify EBS-backed PostgreSQL persistence, S3 access, or
production workload performance. Coordinate those checks with the
infrastructure and storage owners before treating #12 as complete.
