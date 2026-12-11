# Individual Contribution Log

## Campus Lost-and-Found
CSE363 — Cloud Computing Course Project

## 1. Purpose

This document records individual team contributions
throughout the project lifecycle.

Each contribution should be traceable to GitHub Issues,
commits, pull requests, implementation files, research,
test results, or other supporting evidence.

## 2. Team Members and Responsibilities

| Team Member | Assigned Role |
|---|---|
| Maryam Elhabal | Solution Architect / Researcher |
| Catherine Adel | AWS Compute & Networking |
| Omar Ali | Identity & Storage |
| Mohamed Ibrahim | Docker & Deployment |
| Andrew Gamal | Automation & Cost |
| Mahmoud Ahmed | Testing & Documentation |

Assigned responsibilities represent planned work,
not verified completed contributions.

## 3. Contribution Guidelines

- Record contributions throughout the project.
- Record only work that has actually been performed.
- Use the actual date of the contribution.
- Reference the relevant GitHub Issue.
- Include commit or pull request references when applicable.
- Include supporting documentation or test evidence.
- Identify individual responsibilities in collaborative work.
- Record technical research and engineering decisions.
- Document testing, troubleshooting, and peer reviews.
- Never include credentials or sensitive information.
- Ensure contribution records accurately reflect actual work.

## 4. Milestone A — Proposal and Architecture Approval

| Date | Member | Issue | Contribution | Commit / PR | Evidence |
| --- | --- | --- | --- | --- | --- |
| 2026-12-05 | Maryam Elhabal | #1 | Defined the project scope, problem statement, intended users, and key user workflows. | [730fd43](../../commit/730fd43) / #16 | [Proposal PDF](proposal/CloudProposal.pdf) |
| 2026-12-05 | Maryam Elhabal | #1 | Designed the initial AWS cloud architecture and selected the proposed technologies. | [2c5742f](../../commit/2c5742f) / #16 | [Architecture Diagram](architecture/initial-architecture.drawio) |
| 2026-12-05 | Maryam Elhabal | #1 | Prepared the project proposal and preliminary risk assessment. | [730fd43](../../commit/730fd43) / #16 | [Proposal PDF](proposal/CloudProposal.pdf) |
| 2026-12-05 | Maryam Elhabal | #1 | Reviewed and corrected the preliminary AWS cost estimate. | [730fd43](../../commit/730fd43) / #16 | [Proposal PDF](proposal/CloudProposal.pdf) |
| 2026-12-11 | Maryam Elhabal | #1 | Prepared and uploaded the public proposal and initial architecture deliverables. | [730fd43](../../commit/730fd43), [2c5742f](../../commit/2c5742f) / #16 | [Proposal](proposal/) and [Architecture](architecture/) |
| 2026-12-11 | Maryam Elhabal | #2 | Configured AWS Pricing Calculator estimates for EC2, EBS, snapshots, S3, data transfer, and public IPv4. | #18 | `evidence/milestone-a/cost-estimation/` |
| 2026-12-11 | Maryam Elhabal | #2 | Calculated the adjusted monthly infrastructure cost and compared conservative and alternative pricing scenarios. | #18 | `docs/cost/preliminary-cost-estimate.md` |
| 2026-12-11 | Maryam Elhabal | #2 | Identified hidden costs, budget risks, and cost optimization strategies. | #18 | `docs/cost/preliminary-cost-estimate.md` |
| 2026-12-11 | Maryam Elhabal | #2 | Prepared the preliminary cost estimation document, budget monitoring plan, and supporting pricing evidence. | #18 | `docs/cost/preliminary-cost-estimate.md` |



## 5. Milestone B — Technical Checkpoint

| Date | Member | Issue | Contribution | Commit / PR | Evidence |
|---|---|---|---|---|---|
| 2026-12-11 | Maryam Elhabal | #3 | Defined the application scope, target users, and functional requirements. | [bf9735e](../../commit/bf9735e) | [Application Design](architecture/application-design.md) |
| 2026-12-11 | Maryam Elhabal | #3 | Designed the reporting and search user workflows, application pages, and Flask routes. | [a6e00f2](../../commit/a6e00f2), [1c12806](../../commit/1c12806), [7534824](../../commit/7534824) | [Application Design](architecture/application-design.md) |
| 2026-12-11 | Maryam Elhabal | #3 | Designed the PostgreSQL database schema and defined PostgreSQL, Amazon EBS, and Amazon S3 storage responsibilities. | [5702ec8](../../commit/5702ec8) | [Database Design](architecture/application-design.md#7-database-design) |
| 2026-12-11 | Maryam Elhabal | #3 | Created the database entity relationship diagram and integrated it into the application design documentation. | [bef2e27](../../commit/bef2e27), [f2c2c13](../../commit/f2c2c13) | [Database ERD](architecture/database-erd.drawio), [ERD Image](architecture/database-erd.png) |
| 2026-12-11 | Maryam Elhabal | #3 | Implemented the PostgreSQL database initialization script with table definitions, constraints, and automatically generated identifiers and timestamps. | [6101452](../../commit/6101452) | [Database Initialization](../database/init.sql) |
| 2026-12-12 | Maryam Elhabal | #3 | Implemented the responsive home and reporting interfaces using Flask templates, HTML, CSS, and Bootstrap, including university logo integration. | [da9e6e2](../../commit/da9e6e2), [ea6c8ef](../../commit/ea6c8ef) | [Templates](../app/templates/), [Static Files](../app/static/) |
| 2026-12-12 | Maryam Elhabal | #3 | Implemented Flask application configuration, reporting routes, server-side input validation, image extension and size validation, and HTTP request size handling. | [276dc72](../../commit/276dc72) | [Application Configuration](../app/__init__.py), [Flask Routes](../app/routes.py) |
| 2026-12-12 | Maryam Elhabal | #3 | Integrated the reporting workflow with PostgreSQL using parameterized queries, transaction handling, report identifiers, and storage failure handling. Added a safeguard against saving reports with images before S3 integration is available. | [1c34d4e](../../commit/1c34d4e) | [Database Integration](../app/db.py), [Flask Routes](../app/routes.py) |
| 2026-12-12 | Maryam Elhabal | #3 | Performed local frontend testing, eight server-side validation tests, PostgreSQL integration testing, Lost and Found report submissions, and database failure and recovery testing using an isolated Docker container. Documented actual results and collected supporting evidence. | [e5a355c](../../commit/e5a355c) | [Testing Results](../tests/application-testing-results.md), [Testing Evidence](../evidence/milestone-b/application-testing/) |
| 2026-12-12 | Maryam Elhabal | #3 | Corrected duplicated application design documentation and documented the current implementation status, verified local testing results, and pending integration requirements. | [303d8bc](../../commit/303d8bc) | [Application Design](architecture/application-design.md#8-implementation-and-testing-status) |
| 2026-12-12 | Maryam Elhabal | #3 | Prepared initial engineering research notes covering three engineering decisions, feasible alternatives, comparison criteria, technical references, and a repeatable experiment plan. | [292da41](https://github.com/Maliii21/campus-lost-and-found/commit/292da41) | [Initial Research Notes](research/initial-research-notes.md) |
| 2026-12-12 | Maryam Elhabal | #3 | Implemented temporary local image storage, integrated image keys with PostgreSQL, handled storage failures and image cleanup, performed six local integration tests, and updated application documentation and testing evidence. | [e556ffa](https://github.com/Maliii21/campus-lost-and-found/commit/e556ffa) | [Storage Module](../app/storage.py), [Application Design](architecture/application-design.md#78-temporary-local-image-storage), [Testing Results](../tests/application-testing-results.md), [Testing Evidence](../evidence/milestone-b/application-testing/) |

## 6. Milestone C — Final Submission

| Date | Member | Issue | Contribution | Commit / PR | Evidence |
|---|---|---|---|---|---|

## 7. Collaborative Work

Record tasks involving multiple team members and
describe each member's individual contribution.

| Date | Task | Members | Individual Responsibilities | Evidence |
|---|---|---|---|---|

## 8. Peer Reviews

| Date | Reviewer | Author | Pull Request | Review Summary |
|---|---|---|---|---|

## 9. Individual Contribution Summary

Complete this section before the final submission
using verified contribution records.

| Team Member | Technical Contributions | Research / Documentation | Testing / Review | Evidence References |
|---|---|---|---|---|
| Maryam Elhabal | Pending | Pending | Pending | Pending |
| Catherine Adel | Pending | Pending | Pending | Pending |
| Omar Ali | Pending | Pending | Pending | Pending |
| Mohamed Ibrahim | Pending | Pending | Pending | Pending |
| Andrew Gamal | Pending | Pending | Pending | Pending |
| Mahmoud Ahmed | Pending | Pending | Pending | Pending |

## 10. Final Verification

- [ ] All members have documented their contributions.
- [ ] Technical contributions are recorded for every member.
- [ ] GitHub Issue references are accurate.
- [ ] Commit and pull request references are verified.
- [ ] Supporting evidence is available.
- [ ] Collaborative contributions are clearly identified.
- [ ] No sensitive information is included.
- [ ] The contribution summary is consistent with the final report.
- [ ] All team members have reviewed their records.
