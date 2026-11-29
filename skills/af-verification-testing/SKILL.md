---
name: af-verification-testing
description: "Prove that work is correct before reporting it: run tests, builds, linters, and manual checks, and report exactly what was and was not verified. Use at the end of every task."
---

# Verification Before Claiming Done

> ANTIFORGE v1.1.0 | Category: Core Intelligence | Created by Joydip Dey

## Goal
Never claim success without evidence, and never hide what was not checked.

## Use this skill when
- Finishing any code change
- Before a commit or pull request
- When asked whether something works

## Do not use this skill when
- Reading code purely to explain it

## Operating principles
- Evidence beats confidence
- Report unverified items plainly
- Verify the user-visible behavior, not only unit tests
- Re-run checks after the last edit, not before it

## Workflow
1. Run `python scripts/verify.py` to auto-detect the stack and run type check, lint, tests, and build, or run the project's own commands when it defines them
2. Exercise the changed behavior directly: call the endpoint, open the page, run the CLI
3. Test one failure path and one edge case
4. Review the final diff for unintended changes
5. Write the report: checks run, results, and anything unverified with the reason

## Quality gates
- [ ] All relevant commands run after the final edit
- [ ] Failure paths exercised
- [ ] Unverified items listed

## Anti-patterns
- Saying it should work
- Reporting a previous run as current
- Skipping the build because tests passed

## Output expectations
A verification table (check, command, result) ending in an ANTIFORGE-VERDICT line of PASS, FAIL, or INCOMPLETE.

## Bundled resources
- `scripts/verify.py` (ANTIFORGE verify: detect the project stack, run its checks, and print an evidence table and verdict)

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
