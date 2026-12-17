# Decision 03 — Docker Base Image Selection

**Project:** Campus Lost-and-Found
**Course:** CSE363 — Cloud Computing
**Related Issues:** #9, #12
**Related Requirement:** R6
**Author:** Maryam Elhabal
**Date:** 17 December 2026

## 1. Decision Question

Should the Flask application use the standard Python 3.13 Docker base image or the Python 3.13 slim base image?

## 2. Alternatives

- **A — Standard Python Image:** Use `python:3.13`, which includes a broader set of system packages and development tools.
- **B — Slim Python Image:** Use `python:3.13-slim`, which provides a smaller base image with fewer preinstalled system packages.

## 3. Criteria

| Criterion | Standard Image | Slim Image |
|---|---|---|
| Measured image size | 1,575.8 MiB | 193.4 MiB |
| Dependency availability | More preinstalled packages | Additional packages may be required |
| Storage requirements | Higher | Lower |
| Expected transfer requirements | Higher | Lower |
| Application compatibility | Broader system package availability | Required routes verified locally |
| Package footprint | Larger | Smaller |

## 4. Sources

- [Official Python Docker Image](https://hub.docker.com/_/python)
- [Docker Build Best Practices](https://docs.docker.com/build/building/best-practices/)

## 5. Evidence

- **Measured:** Mohamed Ibrahim compared both images on 17 December 2026 using Docker Engine 29.9.3 on Linux/amd64 through Docker Desktop on Windows 11 Pro.
- **Measured:** The standard image occupied 1,652,365,485 bytes, while the slim image occupied 202,784,652 bytes, representing an 87.7% reduction.
- **Observed:** Both builds used the same application source, dependencies, Docker instructions, and non-root user. Only the base image differed.
- **Observed:** The optimized image returned HTTP 200 for the home and database-backed search routes and ran as UID 10001.
- **Engineering opinion:** A smaller image is preferable for the project's limited deployment environment when required functionality remains available.

Evidence: [Docker optimization results](docker-optimization.md) and [Dockerfile](../../Dockerfile).

## 6. Choice and Justification

Alternative B is selected. The Python 3.13 slim image reduces the measured application image size by approximately 1,382.4 MiB while supporting the application functionality verified during local testing.

This selection reduces local image storage requirements and supports the project's container optimization objective without changing the application architecture.

## 7. Limitations

The measured values represent Docker's reported uncompressed image size, not compressed download size, runtime memory, or deployment time.

Build time and production workload performance were not compared. Final AWS deployment verification remains pending.

The selection may be reconsidered if future dependencies require system packages that are unavailable or difficult to maintain in the slim image.