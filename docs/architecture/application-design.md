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
| image_key | TEXT | Nullable | Object key of the associated image in Amazon S3. |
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