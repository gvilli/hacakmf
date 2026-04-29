# 🛡️ Penetration Test Workflow (Security Audit)

**Goal:** regular, standardized review of system security (infrastructure and application) through a dedicated security audit, to proactively detect and fix vulnerabilities.

This workflow is based on best practices and uses standard tools to minimize the external attack surface.

## 1. Preparation (Scope Definition)

Before the test starts, the target must be clearly defined.

- **Target:** IP address or domain (e.g. `admin.example.com`, `116.x.x.x`).
- **Scope:** may the backend be tested? Do external S3/MinIO buckets belong to it?
- **Inform the team:** a pen-test can trigger alerts. The dev/DevOps team must know the time window during which testing happens.

## 2. Execution (the Audit Process)

The test is carried out iteratively, from outside in.

### A. Infrastructure Scanning

- [ ] **Port Scan (`nmap`):** which ports are open? (Target: only 80, 443, and possibly 22 may be "open". Database ports 5432, 6379, 9000 **must** stay internal!)
- [ ] **TLS/SSL Check (`testssl.sh` or Qualys):** are outdated protocols (TLS 1.0/1.1) disabled? Are strong ciphers in use? Is the certificate valid?

### B. Vulnerability Scanning

- [ ] **Automated Scan (`nuclei` / `nikto`):** scan for known CVEs (Common Vulnerabilities and Exposures), exposed `.git` folders, or `.env` files.

### C. Application Logic & Configuration

- [ ] **Security Headers:** are HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, and Permissions-Policy set?
- [ ] **Rate Limiting:** is there protection against brute-force on login routes (e.g. Nginx `limit_req` returning HTTP 429)? _Important: also test alternative paths such as rewrite routes without `/v1/`!_
- [ ] **Authentication Testing:** do protected API endpoints return a clean `401 Unauthorized` without a token? Does the system respond identically to invalid logins (preventing user enumeration)?
- [ ] **Path Traversal & HTTP Methods:** is `GET ../../../etc/passwd` blocked? Are exotic methods such as `TRACE` or unauthorized `PUT/DELETE` disallowed?

## 3. Reporting (the Deliverable)

After the test, a report must be created in the format `docs/PENTEST_YYYY-MM-DD.md`.

- **Structure:** results summary (Critical/High/Medium/Low), passed tests, detailed findings with CVSS scoring and reproduction steps.
- **Comparison:** always compare results with the previous pen-test. Were old findings fixed? Are "Low" findings open for too long?

## 4. Remediation (Fix it!)

- For every finding with severity **CRITICAL** or **HIGH**, the `emergency_hotfix.md` workflow must be triggered immediately.
- **MEDIUM** and **LOW** findings are added as regular tickets (technical debt) into the next sprint (`task.md`).
