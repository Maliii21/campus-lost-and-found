# Contribution Guidelines

## 1. Purpose

This document defines the collaboration workflow for the
CSE363 Campus Lost-and-Found project.

All team members must follow these guidelines to ensure
consistent development, integration, documentation,
security, and individual contribution tracking.

## 2. Repository

https://github.com/Maliii21/campus-lost-and-found

## 3. Branch Ownership

| Member | Role | Branch |
|---|---|---|
| Maryam Elhabal | Solution Architect / Researcher | dev/maryam |
| Catherine Adel | AWS Compute & Networking | dev/catherine |
| Omar Ali | Identity & Storage | dev/omar |
| Mohamed Ibrahim | Docker & Deployment | dev/mohamed |
| Andrew Gamal | Automation & Cost | dev/andrew |
| Mahmoud Ahmed | Testing & Documentation | dev/mahmoud |

The main branch contains the reviewed and integrated
version of the project.

- Do not push directly to main.
- Work on your assigned development branch.
- Do not modify another member's branch without coordination.
- Do not delete permanent development branches.
- Do not force push or rewrite shared commit history.

## 4. Issue Assignment

| Member | Milestone A | Milestone B | Milestone C |
|---|---|---|---|
| Maryam | #1 | #3 | #9 |
| Catherine | N/A | #4 | #10 |
| Omar | N/A | #5 | #11 |
| Mohamed | N/A | #6 | #12 |
| Andrew | #2 | #7 | #13 |
| Mahmoud | N/A | #8 | #14 |

Review the assigned issue, dependencies, deliverables,
and acceptance criteria before starting implementation.

## 5. Initial Git Setup

Install Git and configure your identity:

    git config --global user.name "Your Name"
    git config --global user.email "Your GitHub Email"

Use an email associated with your GitHub account or
your GitHub-provided no-reply email.

Clone the repository:

    git clone https://github.com/Maliii21/campus-lost-and-found.git
    cd campus-lost-and-found

Switch to your assigned branch.

Example for Maryam:

    git switch dev/maryam

Replace dev/maryam with your assigned branch.

## 6. Synchronize Before Starting Work

Ensure that your working directory is clean:

    git status

Retrieve the latest remote changes:

    git fetch origin

Update your development branch:

    git pull --ff-only

Merge the latest main branch into your branch:

    git merge origin/main

If conflicts occur, resolve them carefully and coordinate
with the relevant team members before continuing.

Do not discard another member's changes.

## 7. Development Workflow

1. Open your assigned GitHub Issue.
2. Move the issue to In Progress.
3. Synchronize your development branch.
4. Review the implementation requirements.
5. Implement the required changes.
6. Test the affected functionality.
7. Document technical decisions and results.
8. Record supporting evidence.
9. Update the individual contribution log.
10. Commit and push your changes.
11. Create a Pull Request.
12. Request peer review.
13. Resolve review comments.
14. Merge after approval.
15. Close the issue only when all acceptance criteria are met.

## 8. Commit Guidelines

Use clear and meaningful commit messages.

Recommended format:

    type: short description

Commit types:

- feat: New functionality
- fix: Bug fixes
- docs: Documentation changes
- test: Testing and verification
- refactor: Code restructuring
- chore: Configuration and maintenance
- research: Engineering research
- infra: AWS infrastructure changes
- security: Security improvements
- perf: Performance improvements

Examples:

    feat: implement lost item reporting form
    infra: document VPC and subnet configuration
    fix: resolve PostgreSQL connection error
    test: verify container data persistence
    docs: update AWS deployment instructions
    research: compare EC2 instance types

Review changes before committing:

    git status
    git diff

Stage only the intended files:

    git add path/to/file

Review staged changes:

    git diff --cached

Commit and push:

    git commit -m "type: short description"
    git push

Avoid unrelated changes in the same commit.

## 9. Pull Request Guidelines

Create Pull Requests using:

- Base branch: main
- Compare branch: your assigned development branch

Complete the Pull Request template.

For partial implementation:

    Refs #4

For complete implementation:

    Closes #4

Replace the issue number with the relevant issue.

Use Closes only when all issue acceptance criteria
have been satisfied.

Every Pull Request must receive at least one peer
approval before merging.

Resolve review comments before merging.

Do not delete permanent development branches after merging.

## 10. Project Board Workflow

### To Do

The task has not been started.

### In Progress

The assigned member is actively working on the task.

### Blocked

The task cannot proceed due to an unresolved dependency
or technical limitation.

Document the blocker in the issue.

### In Review

Implementation is complete and awaiting final review.

### Done

Implementation, testing, documentation, and review
have been successfully completed.

Do not mark incomplete issues as Done.

## 11. Testing and Evidence

All verification results must distinguish between
expected and actual behavior.

Record:

- Test objective
- Test environment
- Test steps
- Expected result
- Actual result
- Pass or fail status
- Test date
- Supporting evidence

Never report an unperformed test as successful.

Store sanitized evidence in the relevant milestone folder.

## 12. Individual Contributions

Record actual contributions in:

    docs/contribution-log.md

Include:

- Date
- Team member
- Related issue
- Contribution description
- Commit or Pull Request reference
- Supporting evidence

Each member is responsible for documenting their own work.

## 13. Security Guidelines

This repository is public.

Never commit:

- AWS access keys
- AWS secret access keys
- AWS session tokens
- SSH private keys
- Database passwords
- Actual .env files
- Active presigned URLs
- Sensitive personal information
- Unsanitized screenshots or logs

Use synthetic data for testing.

Use .env.example for configuration documentation.

If credentials are accidentally exposed, immediately
report the incident and revoke or rotate the affected
credentials.

Removing a secret from the latest commit is not enough
to remove it from Git history.

## 14. AWS Academy and Cost Guidelines

- Verify available permissions before provisioning resources.
- Follow the agreed architecture and resource configuration.
- Monitor the available AWS Academy budget.
- Avoid unauthorized chargeable resources.
- Coordinate infrastructure changes with relevant members.
- Document lab restrictions and approved alternatives.
- Do not delete shared infrastructure without coordination.
- Do not delete final demonstration resources prematurely.

## 15. Definition of Done

An issue is complete when:

- [ ] Implementation requirements are satisfied.
- [ ] Required deliverables are available.
- [ ] Relevant tests have been performed.
- [ ] Actual results are documented.
- [ ] Supporting evidence is available.
- [ ] Security and cost considerations are addressed.
- [ ] Documentation is updated.
- [ ] Individual contributions are recorded.
- [ ] Peer review is completed.
- [ ] Changes are merged into main.
- [ ] All acceptance criteria are satisfied.

## 16. Team Communication

Communicate dependencies, blockers, integration changes,
and technical decisions through the relevant GitHub Issues
and agreed team communication channels.

All members are responsible for maintaining a consistent,
secure, reproducible, and well-documented project.
