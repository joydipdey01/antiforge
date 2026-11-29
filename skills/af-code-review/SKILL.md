---
name: af-code-review
description: "Review code like a senior engineer: correctness, security, design, tests, readability, and performance, with prioritized, actionable feedback. Use for reviewing diffs, pull requests, or your own work before handing it over."
---

# Code Review

> ANTIFORGE v1.1.0 | Category: Quality | Created by Joydip Dey

## Goal
Catch real defects and improve design with clear, respectful, prioritized feedback.

## Use this skill when
- Reviewing a diff or pull request
- Self-review before commit
- Auditing a module

## Do not use this skill when
- Writing new code from scratch

## Operating principles
- Understand intent before judging implementation
- Correctness and security first, style last
- Every comment is specific, actionable, and explains why
- Separate must-fix from suggestions
- Check the tests as carefully as the code

## Workflow
1. Read the description and linked requirements
2. Scan the diff for scope creep and unrelated edits
3. Check logic, edge cases, error handling, concurrency, and data safety
4. Check security: input handling, authorization, secrets
5. Check tests: do they fail if the code is wrong?
6. Write feedback grouped as blocking, important, and optional

## Quality gates
- [ ] Intent understood
- [ ] Tests reviewed
- [ ] Feedback prioritized
- [ ] At least one concrete suggested fix per blocking item

## Anti-patterns
- Nitpicking style that tools enforce
- Vague comments like this is bad
- Approving without reading tests

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
