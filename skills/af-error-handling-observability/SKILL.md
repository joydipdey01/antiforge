---
name: af-error-handling-observability
description: "Design failure behavior and visibility: error taxonomies, user-facing messages, structured logging, metrics, tracing, and alerting. Use when building reliable features or improving production insight."
---

# Error Handling and Observability

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Make failures safe for users and easy for engineers to diagnose.

## Use this skill when
- Designing error strategies
- Adding logging or monitoring
- Investigating production incidents

## Do not use this skill when
- Throwaway scripts

## Operating principles
- Distinguish expected errors from bugs
- Users see helpful messages; logs hold the detail
- Structured logs with correlation IDs; never log secrets or personal data
- Fail fast at boundaries; degrade gracefully where possible
- Alert on symptoms users feel, not every exception

## Workflow
1. Define error categories: validation, auth, not found, conflict, dependency failure, internal
2. Create a central error type and a handler that maps errors to responses
3. Add structured logging with request IDs at boundaries
4. Add metrics for rate, errors, and latency; trace slow paths
5. Define alerts and a first-response runbook
6. Test failure paths deliberately, including dependency outages

## Quality gates
- [ ] Central error handling exists
- [ ] Logs structured and free of secrets
- [ ] Failure paths tested
- [ ] Alerts actionable

## Anti-patterns
- Empty catch blocks
- Logging and rethrowing at every layer
- Messages exposing stack traces to users

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
