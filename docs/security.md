# Security Documentation

## Security Measures
- Environment files are excluded using .gitignore.
- Private keys and certificates are excluded.
- Python cache files are excluded.
- App3 database credentials are stored in AWS Secrets Manager for ECS.
- App4 uses restricted S3 permissions.
- AWS IAM permissions should follow the least-privilege principle.

## Secret Scanning
Gitleaks scanned one Git commit and reported no leaks.
A scan of the current working directory is still required.

## Recommendations
- Never commit passwords, access keys, or database credentials.
- Rotate any credentials that may have been exposed.
- Review security settings before deployment.
