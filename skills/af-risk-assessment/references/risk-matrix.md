# Risk Matrix

| Signal | Raises risk |
|---|---|
| Touches auth, sessions, permissions, payments | R2 |
| Database migration, data deletion, backfill | R2 |
| Production config, infrastructure, CI/CD, secrets | R2 |
| Public API or contract change | R1 to R2 |
| Dependency upgrade (major) | R1 to R2 |
| Many files or many modules | R1 |
| Feature code with tests available | R1 |
| Docs, comments, formatting, test-only change | R0 |

Reversibility questions: can `git revert` undo it? does it change data or external state? has anyone else already consumed it?
Blast radius questions: one user, many users, or the whole system? one environment or production?

Process by level: R0 act then verify. R1 recon, plan, build, verify. R2 recon, plan, adversarial review, user approval with rollback plan, small steps, double verification.

---
ANTIFORGE. Copyright © 2026 Joydip Dey. All Rights Reserved.
