# Security Checklist (aligned with OWASP Top 10 themes)

- [ ] Access control enforced server-side on every request
- [ ] Passwords hashed with a modern algorithm (argon2id, bcrypt, scrypt); no custom crypto
- [ ] All queries parameterized; ORM raw queries reviewed
- [ ] Output encoded for context (HTML, attribute, URL, JS); CSP configured
- [ ] CSRF protection on cookie-authenticated state changes
- [ ] File uploads: type and size limits, random names, stored outside web root
- [ ] SSRF: outbound requests restricted to allow-lists
- [ ] Secrets from environment or a secret manager; rotated if ever exposed
- [ ] Dependencies audited; lockfile committed
- [ ] Security headers: HSTS, X-Content-Type-Options, frame-ancestors via CSP, Referrer-Policy
- [ ] Rate limiting and lockout on auth endpoints
- [ ] Logs free of secrets and personal data; security events logged

---
ANTIFORGE. Copyright © 2026 Joydip Dey. All Rights Reserved.
