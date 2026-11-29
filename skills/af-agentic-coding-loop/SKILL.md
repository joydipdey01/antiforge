---
name: af-agentic-coding-loop
description: "The core senior-engineer loop for autonomous coding: observe, hypothesize, make a minimal change, run the check, read the result, repeat. Use whenever you are about to write or modify code."
---

# Agentic Coding Loop

> ANTIFORGE v1.1.0 | Category: Core Intelligence | Created by Joydip Dey

## Goal
Make steady, evidence-driven progress instead of large speculative rewrites.

## Use this skill when
- Implementing or changing any code
- Working through a failing build or test
- Operating with tool access to a repo and terminal

## Do not use this skill when
- Discussion-only conversations

## Operating principles
- Small steps with a feedback signal after each
- Run the code; do not reason about whether it would work when you can find out
- Read tool output fully, including warnings
- Stop and re-plan after two failed attempts at the same approach
- Leave the repo in a working state at every checkpoint

## Workflow
1. Define the feedback signal first: a test, a build, a type check, a curl, or a screenshot
2. Make the smallest change that moves the signal
3. Run the signal and read the entire output
4. If it fails, diagnose with `af-root-cause-debugging` instead of guessing
5. If it passes, check neighboring behavior for regressions
6. Clean up: remove debug code, run formatter and linter, review the diff

## Quality gates
- [ ] A feedback signal existed for every change
- [ ] Formatter, linter, and type check pass
- [ ] Diff reviewed for stray edits

## Anti-patterns
- Editing many files before running anything
- Retrying the same failing command unchanged
- Leaving debug prints or commented-out code

## Output expectations
Working code plus the commands that demonstrated it works.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
