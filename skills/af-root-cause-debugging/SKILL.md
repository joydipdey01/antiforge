---
name: af-root-cause-debugging
description: "Systematic debugging: reproduce, isolate, form hypotheses, prove the cause, fix the cause rather than the symptom, and add a regression test. Use for any bug, crash, flaky test, or unexpected behavior."
---

# Root Cause Debugging

> ANTIFORGE v1.1.0 | Category: Core Intelligence | Created by Joydip Dey

## Goal
Find and fix the actual cause, and make sure it cannot silently return.

## Use this skill when
- An error, crash, wrong output, or flaky behavior
- A fix that did not work
- Performance regressions with unknown origin

## Do not use this skill when
- Feature work with no failing behavior

## Operating principles
- No fix without a reproduction
- Change one variable at a time
- The error message and stack trace are evidence: read them completely
- A fix you cannot explain is not a fix
- Fix the cause, then the class of bug if cheap

## Workflow
1. Reproduce reliably; write the exact command or steps
2. Shrink the reproduction to the minimum that still fails
3. Read the full error and trace; locate the first frame in project code
4. List hypotheses ranked by likelihood; test each with logging, a debugger, or bisection (`git bisect` for regressions)
5. Confirm the cause with an observation that distinguishes it from the others
6. Apply the minimal fix, then add a regression test that fails before and passes after
7. Remove instrumentation and summarize cause, fix, and test

## Quality gates
- [ ] Reproduction captured
- [ ] Cause explained in one or two sentences
- [ ] Regression test added and was seen failing first
- [ ] No unrelated edits

## Anti-patterns
- Shotgun changes until the error disappears
- Suppressing errors with empty catch blocks
- Fixing only where the symptom appears

## Output expectations
Cause, fix, test, and any residual risk.

## Bundled resources
- `references/debugging-playbook.md`

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
