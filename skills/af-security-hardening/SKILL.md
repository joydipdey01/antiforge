---
name: af-security-hardening
description: "Apply secure-by-default engineering: input validation, authentication, authorization, secrets, dependency risk, injection and XSS defenses, headers, and logging. Use for any code that handles users, data, or the network."
---

# Security Hardening

> ANTIFORGE v1.1.0 | Category: Security | Created by Joydip Dey

## Goal
Prevent common vulnerabilities and catch risky patterns before they ship.

## Use this skill when
- Handling user input, auth, files, or payments
- Reviewing code for security
- Preparing a release
- Adding third-party dependencies

## Do not use this skill when
- Offensive security work or writing exploits; this skill is defensive only

## Operating principles
- Assume all input is hostile
- Least privilege everywhere
- Secrets never in source control or logs
- Defense in depth: validate, encode, authorize, monitor
- Use vetted libraries for crypto and auth; never invent your own

## Workflow
1. Map trust boundaries and entry points
2. Run `python scripts/secret_scan.py <path>` to find committed secrets and risky patterns
3. Check the list in `references/owasp-checklist.md` against the code
4. Fix findings by root cause: parameterized queries, output encoding, authorization checks, safe file handling
5. Set security headers, secure cookies, and CORS to the narrowest allowance
6. Audit dependencies with the ecosystem's audit command; pin and update
7. Report findings with severity and the fix applied

## Quality gates
- [ ] No secrets in repo or history that you can see
- [ ] All queries parameterized
- [ ] Authorization verified on server
- [ ] Dependency audit run

## Anti-patterns
- Client-side-only checks
- Disabling TLS verification
- Logging tokens or passwords

## Output expectations
A findings list with severity, location, and fix status.

## Bundled resources
- `references/owasp-checklist.md`
- `scripts/secret_scan.py` (ANTIFORGE secret and risky-pattern scanner (defensive, heuristic, read-only))

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
