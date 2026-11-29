---
name: af-api-design-integration
description: "Design clean REST or RPC APIs and integrate third-party services safely: contracts, versioning, pagination, errors, retries, webhooks, and secrets. Use when exposing or consuming APIs."
---

# API Design and Integration

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Build APIs and integrations that are predictable for clients and resilient to failure.

## Use this skill when
- Defining endpoints or schemas
- Consuming external APIs
- Handling webhooks
- Documenting an API

## Do not use this skill when
- No network interface involved

## Operating principles
- Contract first: write the schema before the handler
- Consistent resources, status codes, and error shapes
- Pagination and filtering from day one for collections
- Treat external services as unreliable: timeouts, retries with backoff, circuit breaking
- Verify webhook signatures; make handlers idempotent

## Workflow
1. Write an OpenAPI or typed schema for each endpoint
2. Define error format and status code policy
3. Implement with validation and authorization
4. For integrations, wrap the vendor in one adapter module and map vendor errors to your own
5. Add timeouts, bounded retries, and logging of request IDs
6. Test with contract tests or recorded fixtures; never hit production in tests

## Quality gates
- [ ] Schema exists and matches behavior
- [ ] Timeouts and retries configured
- [ ] Webhook signatures verified
- [ ] Secrets only from environment

## Anti-patterns
- Leaking internal errors to clients
- Unbounded retries
- Vendor SDK calls scattered across the codebase

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
