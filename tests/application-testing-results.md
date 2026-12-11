# Application Local Testing Results

## 1. Testing Overview

- **Project:** Campus Lost-and-Found
- **Milestone:** B — Technical Checkpoint
- **Related Issue:** #3 — Application Design & Reporting Workflow
- **Tested by:** Maryam
- **Testing date:** 12 December 2026
- **Environment:** Local development
- **Test data:** Synthetic data only

## 2. Testing Environment

| Component | Configuration |
|---|---|
| Operating System | Windows |
| Python | 3.13.1 |
| Flask | 3.1.3 |
| psycopg2-binary | 2.9.13 |
| Docker Engine | 29.9.3 |
| PostgreSQL | 16.16 |
| Application endpoint | http://127.0.0.1:5000 |
| Database host | 127.0.0.1 |
| Database host port | 5433 |
| Database name | lostfound |
| Database table | reports |
| Maximum image size | 5 MiB |
| Maximum HTTP request size | 6 MiB |
| Temporary image storage | local-data/uploads/ |
| Image storage configuration | LOCAL_UPLOAD_PATH |

Flask was executed locally using a Python virtual environment. PostgreSQL was executed in an isolated temporary Docker container named `lostfound-test-db`.

Database credentials and the Flask secret key were configured through environment variables.

## 3. Frontend Testing

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| UI-01 | Open home page | Home page loads successfully | HTTP 200; page displayed | PASS |
| UI-02 | Open reporting page | Reporting form loads successfully | HTTP 200; form displayed | PASS |
| UI-03 | Verify reporting form fields | Required fields and optional image input are displayed | Form fields displayed correctly | PASS |
| UI-04 | Verify navigation between home and reporting pages | Navigation works correctly | Both pages accessible | PASS |
| UI-05 | Verify reporting page responsiveness | Form remains usable at tested viewport sizes | Layout remained usable | PASS |

## 4. Server-side Validation Testing

Invalid requests were submitted directly to the reporting endpoint using curl to test server-side validation independently of browser validation.

| Test ID | Test Input | Expected HTTP Status | Actual HTTP Status | Status |
|---|---|---|---|---|
| VAL-01 | Missing required fields | 400 | 400 | PASS |
| VAL-02 | Invalid report type | 400 | 400 | PASS |
| VAL-03 | Invalid category | 400 | 400 | PASS |
| VAL-04 | Item name containing 101 characters | 400 | 400 | PASS |
| VAL-05 | Location containing 151 characters | 400 | 400 | PASS |
| VAL-06 | Unsupported .txt file | 400 | 400 | PASS |
| VAL-07 | Image file exceeding 5 MiB | 400 | 400 | PASS |
| VAL-08 | HTTP request exceeding 6 MiB | 413 | 413 | PASS |

**Result:** All eight validation tests returned the expected HTTP status codes.

These tests verified HTTP rejection behavior. Individual validation messages and database record counts were not independently verified for each invalid request.

## 5. PostgreSQL Integration Testing

The PostgreSQL container was initialized using `database/init.sql`.

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| DB-01 | Initialize PostgreSQL | Database and reports table created | Initialization completed | PASS |
| DB-02 | Verify database schema | Columns and constraints match the design | Schema verified using psql | PASS |
| DB-03 | Connect Python application to PostgreSQL | Successful database connection | Connection established | PASS |
| DB-04 | Submit Lost report | Report saved and success message displayed | Report ID 1 returned | PASS |
| DB-05 | Submit Found report | Report saved and success message displayed | Report ID 2 returned | PASS |
| DB-06 | Verify stored records | Both reports exist with correct data | Both records verified using SQL | PASS |
| DB-07 | Submit reports without images | Reports saved with NULL image keys | Both image keys verified as NULL | PASS |
| DB-08 | Verify successful submission redirect | POST redirects to reporting page | HTTP 302 followed by HTTP 200 | PASS |

### Stored Test Records

| ID | Item Name | Report Type | Category | Location |
|---|---|---|---|---|
| 1 | Black Backpack | Lost | Bags | Engineering Building |
| 2 | Wireless Mouse | Found | Electronics | University Library |

Both records contained automatically generated timestamps.

## 6. Database Failure and Recovery Testing

### Test Procedure

1. Stop the PostgreSQL test container.
2. Submit a valid Lost report named Blue Notebook.
3. Verify the application response and backend logs.
4. Restart the PostgreSQL container.
5. Verify database readiness and existing records.
6. Confirm that the failed report was not inserted.

| Verification | Expected Result | Actual Result | Status |
|---|---|---|---|
| Database shutdown | Container stops | Exited (0) | PASS |
| Connection failure | Database connection rejected | Connection refused | PASS |
| Application response | User-friendly error message | Unable to save the report. Please try again. | PASS |
| HTTP response | HTTP 500 | HTTP 500 | PASS |
| Backend logging | Database error recorded | psycopg2.OperationalError logged | PASS |
| Database restart | Database accepts connections | Accepting connections | PASS |
| Existing records | Original records retained | Both records retained | PASS |
| Failed report | No additional record inserted | Record count remained 2 | PASS |

This test verified database recovery after stopping and restarting the same container.

### 6.1. Local Image Storage Testing

Following the implementation of the temporary local image storage module, six additional tests were performed on 12 December 2026.

| Test ID | Test Description | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| IMG-01 | Submit a Lost report with a valid PNG image | Image and report saved successfully | Image saved locally; report ID 4 verified in PostgreSQL | PASS |
| IMG-02 | Verify the stored image key | Database image key matches the local filename | Matching image key and local file verified | PASS |
| IMG-03 | Submit a Found report without an image | Report saved with NULL image_key | Report ID 5 saved with NULL image_key | PASS |
| IMG-04 | Submit an unsupported .txt file | HTTP 400; no file or database record created | HTTP 400; zero matching records; existing image unchanged | PASS |
| IMG-05 | Simulate local image storage failure | HTTP 500; no report inserted | HTTP 500; FileExistsError logged; user-friendly error displayed; zero matching records | PASS |
| IMG-06 | Simulate database connection failure after image upload | HTTP 500; temporary image removed; no report inserted | HTTP 500; connection refused; no additional image or report remained; existing data retained | PASS |

**Local image verification:**

| Property | Actual Result |
|---|---|
| Report ID | 4 |
| Item name | Test Blue Backpack |
| Report type | Lost |
| Stored filename | 4990a982f75c42cf9969f3ae5d5ca048.png |
| File size | 122,377 bytes |
| Database image key | local/4990a982f75c42cf9969f3ae5d5ca048.png |

**Failure simulation:**

- Image storage failure was simulated by configuring the upload directory path to point to an existing text file.
- Database failure was simulated by temporarily stopping the isolated PostgreSQL test container.
- The normal upload directory configuration was restored.
- PostgreSQL was restarted and verified using `pg_isready`.
- The existing image remained present, and no additional image remained after the failed database submission.

**Result:** All six local image storage tests passed based on the observed filesystem results, SQL queries, HTTP responses, and application logs.

The successful image submission was verified through filesystem and database inspection rather than a browser success screenshot.

These tests verify the temporary local storage implementation only and do not demonstrate Amazon S3 integration.

## 7. Testing Evidence

Evidence directory: `evidence/milestone-b/application-testing/`

| Evidence File | Description |
|---|---|
| [01-home-page.png](../evidence/milestone-b/application-testing/01-home-page.png) | Home page |
| [02-reporting-page-top.png](../evidence/milestone-b/application-testing/02-reporting-page-top.png) | Reporting form — upper section |
| [03-reporting-page-bottom.png](../evidence/milestone-b/application-testing/03-reporting-page-bottom.png) | Reporting form — lower section |
| [04-lost-report-success.png](../evidence/milestone-b/application-testing/04-lost-report-success.png) | Successful Lost report submission |
| [05-found-report-success.png](../evidence/milestone-b/application-testing/05-found-report-success.png) | Successful Found report submission |
| [06-postgresql-records-verification.png](../evidence/milestone-b/application-testing/06-postgresql-records-verification.png) | Stored database records |
| [07-database-failure-handling.png](../evidence/milestone-b/application-testing/07-database-failure-handling.png) | User-friendly database failure response |
| [08-database-recovery.png](../evidence/milestone-b/application-testing/08-database-recovery.png) | Database restart and record verification |
| [09-local-image-file-verification.png](../evidence/milestone-b/application-testing/09-local-image-file-verification.png) | Locally stored image filename and file size |
| [10-local-image-database-verification.png](../evidence/milestone-b/application-testing/10-local-image-database-verification.png) | PostgreSQL report and matching local image key |

## 8. Observations and Limitations

- A missing database password environment variable initially prevented the Python connection test. The configuration was corrected and the connection test passed.
- The browser requested `/favicon.ico` and received HTTP 404. The application logo loaded successfully.
- The search endpoint was not implemented in the tested application version.
- Actual image upload and retrieval through Amazon S3 remain pending integration.
- Image validation checks file extensions and sizes but does not verify the actual image content.
- Docker Compose integration and container recreation persistence were outside this test scope.
- Successful application submission after database recovery was not independently retested.
- AWS deployment, EBS persistence, IAM, network security, and backup and restore testing remain pending.
- The temporary PostgreSQL container is not a replacement for the project's Docker Compose implementation.
- Temporary local image storage was implemented and tested successfully but does not replace Amazon S3.
- Local image persistence across container recreation has not been verified.
- Image cleanup was verified for the simulated database connection failure only. File storage and database insertion are not a single atomic transaction.
- The final database inspection showed five records, including an additional Blue Notebook record with ID 3. This record was not present in the earlier documented recovery results. Its insertion time and circumstances were not investigated.
- No existing database records or successfully stored images were deleted during the additional tests.
- Authorized image retrieval and coordination of the final S3 storage interface remain pending.

## 9. Conclusion

Local testing successfully verified the reporting interface, server-side validation, PostgreSQL connectivity, Lost and Found report creation, database record storage, optional image fields, and database failure handling.

Six additional tests successfully verified temporary local image storage, database image key consistency, report submission without images, unsupported file rejection, image storage failure handling, and image cleanup following a simulated database connection failure.

The implemented reporting workflow with and without optional images is functional in the tested local environment.

The temporary local storage implementation does not replace Amazon S3, and the isolated PostgreSQL container does not replace the final Docker Compose deployment.

Further integration testing is required after the remaining application and cloud infrastructure components are completed.