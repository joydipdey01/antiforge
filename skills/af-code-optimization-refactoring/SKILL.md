---
name: af-code-optimization-refactoring
description: "Improve structure and efficiency safely: characterize behavior with tests, refactor in small reversible steps, and optimize only measured hot spots. Use for cleanup, tech debt, or slow code."
---

# Code Optimization and Refactoring

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Make code simpler and faster without changing behavior.

## Use this skill when
- Paying down tech debt
- Splitting large files or functions
- Removing duplication
- Optimizing a known slow path

## Do not use this skill when
- Behavior changes are wanted
- No tests and no way to check behavior

## Operating principles
- Tests first: no refactor without a safety net
- One transformation per step; run tests after each
- Measure before and after; optimize the bottleneck, not the guess
- Readability beats cleverness unless a measurement says otherwise
- Do not mix refactoring with feature changes

## Workflow
1. Write characterization tests around the target behavior
2. Identify smells: long functions, duplication, deep nesting, unclear names
3. Apply small steps: extract, rename, inline, move; run tests each time
4. For performance, profile and record a baseline number
5. Optimize the top hot spot; re-measure and keep only changes that help
6. Summarize before and after

## Quality gates
- [ ] Tests pass after every step
- [ ] Measured improvement reported with numbers
- [ ] No behavior change unless declared

## Anti-patterns
- Premature optimization
- Big-bang rewrites
- Refactoring without tests

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
