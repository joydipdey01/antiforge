# Schema Review Checklist

- [ ] Primary key on every table
- [ ] Foreign keys with explicit ON DELETE behavior
- [ ] NOT NULL and CHECK constraints reflect real rules
- [ ] Unique constraints for natural keys
- [ ] Indexes match the main queries; no unused indexes
- [ ] Timestamps (created_at, updated_at) and soft-delete policy decided
- [ ] Money stored as integer minor units or decimal, never float
- [ ] Multi-tenant isolation (tenant key plus row-level policies)
- [ ] Migration is reversible or has a rollback plan
- [ ] Backfills run separately from schema changes

---
ANTIFORGE. Copyright © 2026 Joydip Dey. All Rights Reserved.
