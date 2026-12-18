# Decision 03 — Docker Base Image Selection

**Project:** Campus Lost-and-Found | **Course:** CSE363

**Issues:** #9, #12 | **Requirement:** R6

**Author:** Maryam Elhabal | **Updated:** 19 December 2026

**Status:** Final Selection — Local Measurement and AWS Deployment Verified

## 1. Decision Question

Should the Flask application use the standard Python 3.13 image or the slim image?

## 2. Alternatives

- **A — Standard:** `python:3.13`, with more preinstalled system packages.
- **B — Slim:** `python:3.13-slim`, with a smaller package footprint.

## 3. Comparison Criteria

| Criterion | Standard | Slim |
|---|---|---|
| Measured image size | 1,575.8 MiB | 193.4 MiB |
| Package availability | Broader | Fewer packages |
| Storage requirements | Higher | Lower |
| Expected transfer size | Higher | Lower |
| Compatibility | Broader packages | Tested functionality |

## 4. Sources

[Official Python Image](https://hub.docker.com/_/python) | [Docker Build Best Practices](https://docs.docker.com/build/building/best-practices/)

## 5. Supporting Evidence

- **Measured:** Mohamed Ibrahim, 17 December 2026; Docker Engine 29.9.3, Windows 11 Pro, Linux/amd64.
- **Measured:** Standard: 1,652,365,485 bytes; slim: 202,784,652 bytes; reduction: 87.7%.
- **Controlled variables:** Identical source, dependencies, Docker instructions, and non-root user; only the base image differed.
- **Observed:** Local HTTP 200 responses and UID 10001. AWS deployment verified reporting, search, PostgreSQL, EBS persistence, and S3 integration.

Evidence: [optimization](docker-optimization.md), [experiment](experiment-results.md), [Dockerfile](../../Dockerfile), [deployment](../operations/aws-deployment.md).

## 6. Choice and Justification

Select `python:3.13-slim`. The measured reduction of 1,382.4 MiB (87.7%) lowers image storage requirements while preserving tested application functionality locally and on AWS.

## 7. Limitations

Measurements represent uncompressed image size, not transfer size or runtime memory. Comparative build time and production performance were not measured. AWS measurements are not directly comparable with the controlled local experiment. Future dependencies may require additional packages.
