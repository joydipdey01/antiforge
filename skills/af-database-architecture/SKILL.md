---
name: af-database-architecture
description: "Design schemas, indexes, queries, migrations, and transactions for SQL and document databases, including multi-tenant and audit needs. Use when creating or changing persistent data models."
---

# Database Architecture

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Create data models that are correct, queryable, and safe to evolve.

## Use this skill when
- Designing tables or collections
- Writing migrations
- Diagnosing slow queries
- Choosing between database types

## Do not use this skill when
- No persistence involved

## Operating principles
- Model the domain first, then normalize deliberately
- Constraints belong in the database, not only in code
- Index for real query patterns and verify with the query planner
- Migrations are forward-safe, reversible when possible, and tested on realistic data
- Never build SQL by string concatenation

## Workflow
1. List entities, relationships, and the top ten queries
2. Choose the store with a stated reason
3. Define keys, unique constraints, foreign keys, and nullability
4. Add indexes for the query list; check plans with `EXPLAIN`
5. Write migrations in small steps; plan backfills separately from schema changes
6. Add seed data and access-control rules (row-level policies where supported)

## Quality gates
- [ ] Constraints defined
- [ ] Indexes justified by queries
- [ ] Migration tested up and down
- [ ] Queries parameterized

## Anti-patterns
- Storing JSON blobs to avoid design
- Missing foreign keys
- Destructive migrations with no backup plan

## Output expectations
Schema, migration files, and a short data-model doc.

## Bundled resources
- `references/schema-review-checklist.md`

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
