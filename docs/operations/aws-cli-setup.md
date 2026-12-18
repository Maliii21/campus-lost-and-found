# AWS CLI Setup and Authentication

## 1. Project Information

- Project: Campus Lost-and-Found
- Responsible Member: Andrew Gamal
- Related Issues: #7 and #13
- Milestone: B
- Verification Date: December 18, 2026
- AWS Region: us-east-1

## 2. Environment and Prerequisites

| Component | Verified Configuration |
|---|---|
| Operating system | Windows 11 |
| AWS CLI | Version 2.38.5 |
| Shell | PowerShell |
| Bash | GNU Bash 5.3.9 |
| Git | Version 2.54.0 |
| AWS environment | AWS Academy Learner Lab |
| Local AWS profile | andrew-lab |

## 3. AWS CLI Installation Verification

AWS CLI v2 was available on the local workstation.

The installation was verified using:

```powershell
aws --version
```

The command returned AWS CLI version 2.38.5 successfully.

## 4. Temporary Credential Configuration

Temporary credentials are obtained from the authorized AWS Academy Learner Lab through the AWS Details panel.

The credentials include:

- AWS access key ID.
- AWS secret access key.
- AWS session token.

The credentials are stored outside the project repository in the local AWS credentials file:

```text
$HOME\.aws\credentials
```

The named profile uses the following structure:

```ini
[andrew-lab]
aws_access_key_id = YOUR_ACCESS_KEY
aws_secret_access_key = YOUR_SECRET_KEY
aws_session_token = YOUR_SESSION_TOKEN
```

The values above are placeholders. Actual credentials must never be committed to GitHub or included in documentation or screenshots.

## 5. Region and Profile Configuration

```powershell
aws configure set region us-east-1 --profile andrew-lab

$env:AWS_PROFILE = "andrew-lab"

aws configure list-profiles

aws configure get region
```

Expected results:

- The named profile is available.
- The configured region is us-east-1.

Both results were verified successfully.

## 6. Identity Verification

```powershell
aws sts get-caller-identity --profile andrew-lab --region us-east-1 --no-cli-pager
```

The command successfully returned the authenticated AWS identity after the credentials file issue was resolved.

Sensitive account and credential information must be excluded from published evidence.

## 7. EC2 Workload Authentication

The deployed EC2 instance uses the AWS Academy managed LabInstanceProfile.

Applications and AWS CLI operations on EC2 should use the instance role through the AWS credential provider chain instead of embedding access keys in source code or container configuration.

## 8. Troubleshooting

| Issue | Cause | Resolution |
|---|---|---|
| NoCredentials | Local credentials were unavailable | Configure authorized temporary credentials |
| Credentials not detected | File saved as credentials.txt | Rename the file to credentials without an extension |
| ExpiredToken | Temporary session has expired | Renew credentials from the authorized Learner Lab session |
| AccessDenied | AWS Academy permission restrictions | Document the restriction and use an authorized alternative |

The first two issues were encountered and resolved during the actual setup. ExpiredToken and AccessDenied are documented as potential troubleshooting scenarios, not observed failures during this setup.

## 9. Credential Renewal and Security

When temporary credentials expire, obtain a new authorized credential set and replace all three values in the local profile.

Repeat STS identity verification before continuing AWS operations.

Do not share credentials, commit credential files, publish session tokens or create permanent IAM access keys to bypass Learner Lab restrictions.

## 10. Verification Results

| Test | Actual Result | Status |
|---|---|---|
| AWS CLI installation | Version 2.38.5 | PASS |
| Named profile | andrew-lab | PASS |
| Region configuration | us-east-1 | PASS |
| Temporary authentication | Successful | PASS |
| STS identity verification | Successful | PASS |

## 11. Evidence

- `evidence/milestone-b/cli-operations/01-aws-cli-identity.png`

## 12. Conclusion

AWS CLI v2 was successfully configured and authenticated using temporary AWS Academy credentials. The local environment was ready for authorized infrastructure inspection and automation operations.