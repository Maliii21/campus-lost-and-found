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