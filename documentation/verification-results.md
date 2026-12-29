# Week 2 - Security Verification Results

## 1. Container Least Privilege (35%)

Implemented:
- Dedicated non-root user: `appuser`.
- Read-only application container filesystem.
- All Linux capabilities dropped from the application container.
- Nginx capabilities restricted to explicitly configured capabilities.
- No privilege escalation.
- Container health checks configured.

Status: Configuration reviewed.

Runtime verification: Pending Docker installation.

## 2. Nginx TLS & Security Headers (35%)

Implemented:
- TLS 1.2 and TLS 1.3.
- HTTP to HTTPS redirect.
- HSTS security header.
- Content-Security-Policy.
- X-Frame-Options: DENY.
- X-Content-Type-Options: nosniff.
- Server version disclosure disabled.
- Hidden files blocked.

TLS Verification:
- Certificate subject: CN=localhost.
- Certificate validity: 29 December 2026 to 29 December 2027.
- Certificate type: Self-signed.
- Certificate and private key matching: Passed.
- Verification method: SHA-256 public key comparison.
- Certificate and private key fingerprints matched exactly.

Status: Configuration and certificate checks completed.

Runtime verification: Pending Docker installation.

## 3. Edge Rate Limiting (15%)

Implemented:
- Protected endpoint: `/api/auth`.
- Request limit: 5 requests per second per client IP.
- Burst allowance: 10 requests.
- Excess requests response: HTTP 429.
- Client identification: `$binary_remote_addr`.

False Positive Consideration:

Multiple users behind a shared university or office NAT may share one public IP and trigger the same rate limit.

Mitigation:
- Monitor legitimate traffic.
- Review access logs.
- Adjust rate limits carefully if legitimate users are affected.

Status: Configuration reviewed.

Runtime abuse testing: Pending Docker installation.

## 4. Verification Evidence (15%)

Completed checks:
- Git whitespace error check: No whitespace errors reported.
- TLS certificate and private key generated.
- Certificate and private key matching: Passed.
- Certificate validity dates checked.
- TLS certificate directory excluded through `.gitignore`.
- Git tracking check: No certificate files tracked.
- Gitleaks Git history scan: Passed; no leaks found.
- Six Git commits scanned.
- Local TLS certificate files remain excluded from version control.

Gitleaks directory scan:
- Three findings detected in local TLS files.
- Files: `tls-new.pfx`, `tls.pfx`, `tls.key`.
- Findings identified as certificate bundles and a private key.
- These files are intentionally kept locally and excluded from Git.

Pending runtime tests:
- Nginx configuration syntax test.
- HTTPS security header test.
- HTTP to HTTPS redirect test.
- Rate limiting abuse test.
- Container non-root user verification.
- Container read-only filesystem verification.
- Container health check verification.

## 5. Rollback and Containment

- Keep a backup of the last working Nginx configuration.
- Restore the backup if Nginx configuration fails.
- Run `nginx -t` before reloading Nginx.
- Temporarily adjust rate limiting if legitimate users are blocked.
- Revert to the previous known-good container image if a security change breaks the application.
- Stop affected containers if a security failure occurs.
- Never commit private keys, passwords, or tokens.
- Rotate compromised credentials and keys.
- Review repository access if a secret exposure occurs.