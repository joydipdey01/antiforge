---
name: af-project-recon
description: "Build a complete mental model of an existing codebase before changing it: stack, entry points, architecture, conventions, dependencies, tests, and risks. Use before modifying any unfamiliar project."
---

# Project Reconnaissance

> ANTIFORGE v1.1.0 | Category: Core Intelligence | Created by Joydip Dey

## Goal
Know the project well enough that every change fits its existing architecture and conventions.

## Use this skill when
- Opening a repo for the first time
- Before a refactor or feature that spans modules
- Before diagnosing a bug whose location is unknown

## Do not use this skill when
- You already inspected this repo in the current session and nothing changed

## Operating principles
- Read before write; map before change
- Follow the project's conventions even when you would choose differently
- Dependencies and lockfiles reveal real constraints, not the README
- Record findings so later steps do not re-discover them

## Workflow
1. Run `python scripts/recon.py <repo-root>` for a fast inventory of languages, manifests, entry points, test setup, CI, and large files
2. Read README, contribution docs, and any agent instruction files (`AGENTS.md`, `GEMINI.md`)
3. Trace one request or user action end to end through the code
4. List conventions: naming, folder layout, error handling, state management, styling approach
5. Identify test commands and run them once to learn the baseline
6. Write a short recon note: stack, architecture, conventions, baseline test status, risks

## Quality gates
- [ ] Stack and entry points identified
- [ ] Baseline tests run and result recorded
- [ ] Conventions listed
- [ ] Risky or fragile areas flagged

## Anti-patterns
- Skimming only the README
- Assuming the framework version
- Introducing a second pattern for something the project already solves

## Output expectations
A recon note of 15 lines or fewer that later steps can cite.

## Bundled resources
- `references/recon-checklist.md`
- `scripts/recon.py` (ANTIFORGE project recon: fast read-only inventory of a repository)

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
