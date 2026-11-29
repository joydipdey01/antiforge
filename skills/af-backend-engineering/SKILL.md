---
name: af-backend-engineering
description: "Build reliable services: layered structure, validation, authentication, authorization, background jobs, caching, idempotency, and structured logging. Use for server-side features and services."
---

# Backend Engineering

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Create backends that behave correctly under bad input, retries, and partial failure.

## Use this skill when
- Implementing endpoints, services, or jobs
- Adding auth, queues, or caching
- Hardening existing backend code

## Do not use this skill when
- Static front-end work

## Operating principles
- Validate at the boundary and trust nothing from clients
- Authorization is checked on every request, close to the data
- Operations that can be retried must be idempotent
- Fail loudly and log with context, never with secrets
- Keep business logic out of route handlers

## Workflow
1. Define the contract: inputs, outputs, errors, status codes
2. Validate input with a schema; return consistent error shapes
3. Implement logic in a service layer; handlers only translate
4. Add authorization checks and rate limits where abuse is plausible
5. Use transactions for multi-step writes; design for retries
6. Add structured logs and a health endpoint; test happy, invalid, and unauthorized paths

## Quality gates
- [ ] Input validated by schema
- [ ] Authorization tested
- [ ] Consistent error responses
- [ ] Logs contain no secrets

## Anti-patterns
- Business logic inside controllers
- Trusting client-supplied user IDs
- Swallowing exceptions

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
