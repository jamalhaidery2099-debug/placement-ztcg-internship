# Week 2 - Security Rollback and Containment Plan

## 1. Nginx Configuration Failure
- Keep a backup of the last working `nginx.conf`.
- Restore the backup if the new configuration fails.
- Run `nginx -t` before reloading Nginx.
- Do not deploy an invalid configuration.
- Verify HTTPS access after restoring the previous configuration.

## 2. TLS Certificate Failure
- Verify certificate and private key paths.
- Check certificate expiration and key permissions.
- Replace an expired or invalid certificate with a valid certificate.
- Never expose private keys in logs, Git, or GitHub.
- Restart Nginx only after certificate verification.

## 3. Rate Limiting False Positives
- Shared university and office NAT IPs may represent multiple legitimate users.
- Review access logs before blocking traffic.
- Temporarily adjust the rate limit if legitimate users are affected.
- Monitor suspicious requests after making changes.
- Avoid permanently disabling rate limiting.

## 4. Container Security Failure
- Stop the affected container if a security failure is detected.
- Revert to the last known-good image or configuration.
- Investigate permissions, capabilities, and container settings.
- Keep the application isolated until the issue is resolved.
- Restart only after security checks pass.

## 5. Secret Exposure
- Immediately restrict access to exposed credentials.
- Revoke or rotate compromised keys, passwords, and tokens.
- Remove exposed secrets from repository history where necessary.
- Review repository access and audit logs.
- Never reuse compromised credentials.

## 6. Recovery and Verification
- Restore the last known-good configuration.
- Verify application health and HTTPS availability.
- Check security headers and rate-limiting configuration.
- Confirm that private keys and secrets are not tracked by Git.
- Document the incident, corrective actions, and verification results.

**Note:** Runtime rollback and recovery procedures require Docker and Nginx runtime testing. These tests are pending.
