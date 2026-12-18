# Engineering Experiment — Docker Image Size Comparison

**Project:** Campus Lost-and-Found

**Course:** CSE363 — Cloud Computing

**Related Issues:** #9, #12

**Related Requirement:** R6

**Related Decision:** Decision 03 — Docker Base Image Selection

**Experiment performed by:** Mohamed Ibrahim

**Research analysis and documentation:** Maryam Elhabal

**Experiment date:** 17 December 2026

**Status:** Completed — Local Experiment; Subsequent AWS Deployment Verified

## 1. Experiment Objective

Evaluate the effect of selecting a smaller Python base image on the final Flask application image size while maintaining the application functionality verified during local testing.

## 2. Research Question

How much does replacing `python:3.13` with `python:3.13-slim` reduce the application image size?

## 3. Experimental Environment

| Component | Configuration |
|---|---|
| Operating system | Windows 11 Pro |
| Container platform | Docker Desktop |
| Docker Engine | 29.9.3 |
| Container architecture | Linux/amd64 |
| Baseline image | python:3.13 |
| Optimized image | python:3.13-slim |
| Measurement method | Docker image inspect — .Size |
| Measurement unit | Bytes and MiB |

## 4. Experimental Variables

### Independent Variable

Python Docker base image.

### Dependent Variable

Final application image size reported by Docker.

### Controlled Variables

- Application source code.
- Python dependency versions.
- Dockerfile instructions other than the base image.
- Non-root application user.
- Build environment and container architecture.

Only the base image was changed between the two configurations.

## 5. Experimental Methodology

1. Use the existing optimized application Dockerfile.
2. Generate a temporary baseline Dockerfile by replacing `python:3.13-slim` with `python:3.13`.
3. Build both application images using the same source and dependency configuration.
4. Inspect the reported image size of each configuration using Docker.
5. Calculate the absolute and percentage reduction in image size.
6. Verify the optimized application's home route, database-backed search route, and runtime user.
7. Remove the temporary benchmark container and temporary Dockerfile.

The original experiment documentation includes the reproduction commands and base image digests.

Source: [Docker optimization documentation](docker-optimization.md).

## 6. Measured Results

| Configuration | Image Size (Bytes) | Image Size (MiB) |
|---|---:|---:|
| Standard Python 3.13 | 1,652,365,485 | 1,575.8 |
| Python 3.13 Slim | 202,784,652 | 193.4 |
| Absolute reduction | 1,449,580,833 | 1,382.4 |

### Percentage Reduction

Image Size Reduction (%) = ((Baseline Size - Optimized Size) / Baseline Size) × 100

Image Size Reduction = ((1,652,365,485 - 202,784,652) / 1,652,365,485) × 100

**Measured reduction: 87.7%.**

## 7. Runtime Verification

| Verification | Actual Result | Status |
|---|---|---|
| Optimized application startup | Application running | PASS |
| Home route | HTTP 200 | PASS |
| Database-backed search route | HTTP 200 | PASS |
| Runtime user | UID 10001, GID 10001 | PASS |

These checks confirm that the optimized image supported the tested application functionality in the local environment.

## 8. Results Analysis

The optimized application image is approximately 12.3% of the baseline image size.

The measured reduction of 87.7% demonstrates that base image selection has a substantial effect on the final application image footprint.

The optimized image also passed the documented runtime checks. Therefore, the smaller image provides a measurable storage benefit without preventing the functionality verified during the experiment.

Reduced registry transfer requirements and improved deployment efficiency are potential benefits, but they were not directly measured.

The results support selecting `python:3.13-slim` for the current application.

## 9. Limitations

- The experiment was performed locally rather than on AWS EC2.
- Docker reports uncompressed image size, not compressed registry transfer size.
- Build time was not compared because network and cache conditions could influence the results.
- Runtime memory consumption, CPU utilization, and application performance were not measured.
- The available evidence reports one size measurement per configuration.
- Runtime verification does not establish full functional equivalence under every workload.
- Future application dependencies may change the measured image size.
- EBS-backed persistence, S3 integration, and AWS recovery were verified separately and were not part of this controlled image-size experiment.

## 10. Conclusion

The experiment demonstrates an 87.7% reduction in application image size through the selection of the Python 3.13 slim base image.

The measured results support the engineering selection documented in Decision 03 and provide quantitative evidence for the project's container optimization requirement.

Subsequent AWS deployment and redeployment verified container health, non-root execution, reporting, search, PostgreSQL connectivity, EBS persistence, and S3 image integration. These results support deployment suitability but do not constitute a comparative AWS image-size experiment. The original measured reduction remains 87.7%.

## 11. Supporting Evidence

- [Original experiment documentation and reproduction commands](docker-optimization.md)
- [Engineering Decision 03](decision-03.md)
- [Application Dockerfile](../../Dockerfile)
- [Docker Compose configuration](../../compose.yaml)
- [Independent local verification results](../../tests/milestone-b-results.md)
- [Final AWS deployment and redeployment verification](../operations/aws-deployment.md)
