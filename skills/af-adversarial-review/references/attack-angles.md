# Attack Angles

1. Inputs: empty, huge, malformed, hostile, unicode, negative, duplicate.
2. State: stale caches, partial writes, retries, double submits, concurrency, ordering.
3. Scale: ten times the data or users, slow dependencies, memory growth.
4. Failure: dependency down, timeout, disk full, network partition, half-completed migration.
5. Security: authorization gaps, injection, data exposure, secret handling, abuse.
6. Operations: deploy order, rollback, monitoring, config drift, backups.
7. People: confusing UX, unclear docs, a teammate misusing the API, future maintainers.

Pre-mortem prompt: "It is six months from now and this caused an incident. What happened?"

---
ANTIFORGE. Copyright © 2026 Joydip Dey. All Rights Reserved.
