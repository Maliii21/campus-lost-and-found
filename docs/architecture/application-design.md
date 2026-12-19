# Application Design


## Milestone C - Final Integration Update

Updated: 19 December 2026.

The original design and local testing sections below are retained
as historical development records.

The final application is deployed on AWS EC2 using Docker Compose,
PostgreSQL with EBS-backed persistent storage, and private Amazon S3
image storage.

The storage interface now supports S3 image upload, temporary
presigned image retrieval and image version cleanup following
failed report creation.

S3 cleanup was verified on AWS using controlled database insertion
failure simulation on 19 December 2026.

See:

- [Final architecture rationale](architecture-rationale.md)
- [S3 configuration](../aws/s3-configuration.md)
- [Storage security test results](../../tests/storage-security-results.md)


## 1. Overview

Campus Lost-and-Found is a cloud-based application that allows university students, faculty members, and staff to report and search for lost and found items.

## 2. Target Users

- University students.
- Faculty members.
- University staff.

## 3. Functional Requirements

| ID | Requirement | Description |
|---|---|---|
| FR-01 | Report a lost item | Allow users to submit information about a lost item. |
| FR-02 | Report a found item | Allow users to submit information about a found item. |
| FR-03 | Upload an image | Allow users to attach an optional image to a report. |
| FR-04 | Persistent storage | Store report information in PostgreSQL and uploaded images in Amazon S3. |
| FR-05 | Search and filter reports | Allow users to search by item name, report type, category, and location. |
| FR-06 | Retrieve and display reports | Display matching reports and provide authorized access to associated images. |

## 4. Application Scope

The application provides a simple web interface supporting two core workflows:

- Reporting lost and found items.
- Searching and retrieving existing reports.

The application uses synthetic demonstration data and does not require sensitive personal information.

The application design focuses on the required cloud computing functionality without unnecessary additional features.

## 5. User Workflows

### 5.1. Reporting Workflow

1. The user opens the application home page.
2. The user selects the reporting option.
3. The user selects the report type (Lost or Found).
4. The user enters the item name, description, category, and location.
5. The user optionally attaches an image.
6. The application validates the submitted information.
7. If validation fails, the application displays an error message and allows the user to correct the input.
8. If an image is provided, the application uploads it to Amazon S3.
9. The application stores the report information and the associated S3 object key, when available, in PostgreSQL.
10. The application displays a success message after the report has been stored successfully.

If a required storage operation fails, the application displays an error instead of confirming successful submission.

### 5.2. Search Workflow

1. The user opens the search page.
2. The user enters optional search criteria or selects available filters.
3. The application validates the supplied search parameters.
4. If validation fails, the application displays an appropriate error message.
5. The application queries PostgreSQL using parameterized statements.
6. The application displays matching reports, ordered from newest to oldest.
7. If no matching reports exist, the application displays an appropriate message.
8. If a database operation fails, the application displays a user-friendly error message.

The search workflow supports:

- Case-insensitive partial matching by item name.
- Filtering by report type (Lost or Found).
- Case-insensitive partial matching by location.
- Filtering by category.
- Combining multiple active filters using AND conditions.
- Retrieving all reports when no filters are supplied.
- Clearing active search filters.

The current implementation displays image placeholders for reports with and without associated image keys.

Authorized retrieval of associated images from Amazon S3 remains pending integration.

## 6. Application Pages and Routes

### 6.1. Application Pages

| Page | Template | Purpose |
|---|---|---|
| Home Page | index.html | Provide navigation to the two core user workflows. |
| Report Item Page | report.html | Display the lost and found item reporting form. |
| Search Page | search.html | Allow users to search and view existing reports. |

### 6.2. Flask Routes

| Route | HTTP Method | Description |
|---|---|---|
| / | GET | Render the application home page. |
| /report | GET | Render the item reporting form. |
| /report | POST | Validate submitted data, process the image upload, and store the report. |
| /search | GET | Search and filter reports by item name, report type, category, and location, and display matching results. |

### 6.3. Application Interface

The application interface will use HTML, CSS, and Bootstrap with Flask templates.

The Flask application will be accessible through port 5000. PostgreSQL will communicate with the application through the internal Docker network without publishing its database port.

The interface will remain simple and focus on the two core user workflows defined in the project proposal.

## 7. Database Design

### 7.1. Database Overview

PostgreSQL will be used as the relational database for storing lost and found item reports.

The application requires a single table named `reports` to support the reporting and search workflows without unnecessary database complexity.

Item images will be stored in Amazon S3, while their corresponding object keys will be stored in PostgreSQL.

### 7.2. Reports Table Schema

| Column | Data Type | Constraints | Description |
|---|---|---|---|
| id | INTEGER | PRIMARY KEY, GENERATED ALWAYS AS IDENTITY | Unique report identifier. |
| item_name | VARCHAR(100) | NOT NULL | Name of the reported item. |
| description | TEXT | NOT NULL | Detailed description of the item. |
| category | VARCHAR(50) | NOT NULL | Item category. |
| location | VARCHAR(150) | NOT NULL | Location where the item was lost or found. |
| report_type | VARCHAR(5) | NOT NULL, CHECK | Report type: Lost or Found. |
| image_key | TEXT | Nullable | Storage key of the associated image. Uses a temporary local key during local development and an S3 object key after cloud integration. |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT CURRENT_TIMESTAMP | Date and time of report creation. |

### 7.3. Supported Categories

The application will support the following predefined categories:

- Electronics
- Bags
- Books & Stationery
- Keys
- ID Cards
- Clothing
- Other

The reporting form and search interface will use the same category values.

### 7.4. Data Validation

- All report fields are required except the image.
- Required text fields must not be empty or contain only whitespace.
- Report type must be either Lost or Found.
- Category must match one of the predefined categories.
- Text fields must comply with the defined database length limits.
- Report identifiers and creation timestamps are generated automatically.
- Database queries will use parameterized statements to prevent SQL injection.

### 7.5. Storage Responsibilities

**PostgreSQL**

Stores structured report information and the associated S3 object key.

**Amazon EBS**

Provides persistent storage for PostgreSQL data on the EC2 instance.

**Amazon S3**

Stores uploaded item images. Images will remain private and will be accessed through authorized mechanisms.

### 7.6. Design Rationale

A single-table database design is sufficient for the two core user workflows.

The use of predefined categories avoids the need for additional tables and relationships.

Separating structured report information from image files allows the application to use PostgreSQL and Amazon S3 according to their respective storage purposes.

### 7.7. Entity Relationship Diagram

The following ERD illustrates the database schema of the Campus Lost-and-Found application.

![Database ERD](database-erd.png)

### 7.8. Temporary Local Image Storage

Until Amazon S3 integration is available, the reporting workflow uses a temporary local image storage implementation for development and testing.

The implementation is provided by `app/storage.py` and supports the following operations:

- `upload_image(image)`: Stores an uploaded image and returns its storage key.
- `delete_image(image_key)`: Removes a locally stored image when cleanup is required.

The temporary storage configuration includes:

- Default storage directory: `local-data/uploads/`.
- Configurable storage path through `LOCAL_UPLOAD_PATH`.
- Unique filenames generated using UUIDs.
- Allowed file extensions: JPG, JPEG, PNG, and WEBP.
- Maximum image size: 5 MiB.
- Local image keys use the `local/` prefix.
- Reports without images retain a NULL `image_key`.
- Uploaded files are excluded from Git version control.
- The storage directory is located outside the Flask static directory.

The application stores the image before inserting the report into PostgreSQL. If image storage fails, the report is not inserted. If database insertion fails, the application attempts to remove the uploaded image.

This implementation is a temporary development placeholder and does not replace Amazon S3. Image content validation, authorized image retrieval, and persistence across container recreation have not been implemented or verified for this local storage configuration.

The storage interface remains subject to coordination with the team member responsible for Amazon S3 integration.

## 8. Implementation and Testing Status

### 8.1. Current Implementation Status

| Requirement | Current Status |
|---|---|
| FR-01 — Report a lost item | Implemented and locally tested, including temporary local image upload. |
| FR-02 — Report a found item | Implemented and locally tested without image upload. |
| FR-03 — Upload an image | Optional image input, extension and size validation, and temporary local image storage implemented and tested. Amazon S3 integration pending. |
| FR-04 — Persistent storage | PostgreSQL report storage and temporary local image storage implemented and locally tested. Amazon S3 and EBS integration pending. |
| FR-05 — Search and filter reports | Implemented and locally tested, including individual filters, combined filters, case-insensitive matching, and empty results. |
| FR-06 — Retrieve and display reports | Report retrieval and display implemented and locally tested. Image placeholders implemented. Authorized image retrieval from Amazon S3 remains pending. |

### 8.2. Local Testing Results

Local testing successfully verified:

- Home page and reporting interface.
- Eight server-side validation tests.
- PostgreSQL database initialization and schema verification.
- Successful Lost and Found report submissions.
- Database record storage and optional image fields.
- Database connection failure handling.
- Database recovery and record retention after restarting the same test container.
- Temporary local image upload and unique filename generation.
- Matching local image keys in PostgreSQL.
- Report submission without images after local storage integration.
- Rejection of unsupported image extensions without creating files or database records.
- Image storage failure handling without inserting incomplete reports.
- Temporary image cleanup following a simulated database connection failure.
- Retrieval and display of existing PostgreSQL reports.
- Case-insensitive item name search.
- Filtering by report type, location, and category.
- Combined search filters.
- Empty search results and clearing active filters.
- Search input validation.
- Search database failure handling and recovery.
- Responsive search form and report cards.
- Image placeholders for reports with and without associated image keys.

Detailed test results and supporting evidence are available in:

- [Application Local Testing Results](../../tests/application-testing-results.md)
- [Application Testing Evidence](../../evidence/milestone-b/application-testing/)
- [Search Testing Evidence](../../evidence/milestone-b/search-testing/)

### 8.3. Pending Integration

Both core application workflows, reporting and searching for lost and found items, are functional in the tested local environment using PostgreSQL and temporary local image storage.

Further integration is required for:

- Amazon S3 image storage.
- Authorized image retrieval and display.
- Docker Compose deployment and integration testing.
- AWS infrastructure integration and Amazon EBS persistence.

The temporary local image storage implementation is not a replacement for Amazon S3.

The current search interface displays image placeholders instead of retrieving stored images.

The temporary PostgreSQL container used during local testing does not replace the final Docker Compose deployment or demonstrate Amazon EBS persistence.

Local image storage persistence across container recreation has not been verified. Image cleanup was verified for the simulated database connection failure but is not guaranteed for every possible failure scenario.

The storage interface and remaining integration requirements are subject to team coordination.
