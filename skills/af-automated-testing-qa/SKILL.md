---
name: af-automated-testing-qa
description: "Design and write reliable tests across the pyramid: unit, integration, contract, end-to-end, and visual; manage fixtures, flakiness, and coverage meaningfully. Use when adding or improving tests."
---

# Automated Testing and QA

> ANTIFORGE v1.1.0 | Category: Quality | Created by Joydip Dey

## Goal
Create fast, trustworthy tests that catch real regressions.

## Use this skill when
- Adding tests to features or bug fixes
- Setting up a test framework
- Fixing flaky tests
- Planning QA

## Do not use this skill when
- Throwaway prototypes

## Operating principles
- Test behavior, not implementation details
- Many fast unit tests, fewer integration tests, a few critical end-to-end flows
- Each test has one reason to fail and a clear name
- Deterministic tests: control time, randomness, and network
- Coverage is a smell detector, not a goal

## Workflow
1. Identify risks and critical user flows
2. Choose levels: logic in unit tests, boundaries in integration tests, journeys in end-to-end tests
3. Write tests in arrange-act-assert form with descriptive names
4. Cover edge cases: empty, large, invalid, concurrent, unauthorized
5. Mock only external boundaries
6. Run the suite repeatedly to detect flakiness; fix the cause, never add blind retries

## Quality gates
- [ ] Critical flows covered
- [ ] Tests deterministic across repeated runs
- [ ] Failure messages are diagnostic
- [ ] Suite runs in CI

## Anti-patterns
- Asserting on private internals
- Sleeping instead of waiting for conditions
- Snapshot tests nobody reads

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
