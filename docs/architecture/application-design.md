# Application Design

## 1. Overview

Campus Lost-and-Found is a cloud-based application that allows university students, faculty members, and staff to report and search for lost and found items.

## 2. Target Users

- University students.
- Faculty members.# Application Design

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

The application design focuses on the required cloud computing functionality without unnecessary additional features.# Application Design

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
2. The user enters search criteria or selects available filters.
3. The application queries PostgreSQL for matching reports.
4. The application provides authorized access to associated images stored in Amazon S3, when available.
5. The application displays matching reports.
6. If no matching reports exist, the application displays an appropriate message.