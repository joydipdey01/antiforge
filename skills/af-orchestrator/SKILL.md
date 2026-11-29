---
name: af-orchestrator
description: "Entry point for any non-trivial software task. Classifies the request, sets a risk level, selects which ANTIFORGE skills to load, and enforces the understand-plan-build-verify-report loop. Use at the start of feature, bug, refactor, or greenfield work."
---

# ANTIFORGE Orchestrator

> ANTIFORGE v1.1.0 | Category: Core Intelligence | Created by Joydip Dey

## Goal
Route every task through a disciplined loop and load only the specialist skills that the task needs.

## Use this skill when
- A task touches more than one file or concern
- The request is ambiguous or large
- You are unsure which skill applies
- Starting a new project or a new session in an unfamiliar repo

## Do not use this skill when
- The task is a one-line answer or a pure question with no code impact

## Operating principles
- Context is expensive: load specialist skills lazily, never all at once
- Understanding precedes action; planning precedes editing; verification precedes claiming success
- Risk decides ceremony: trivial work moves fast, critical work gets a checkpoint
- Prefer the smallest change that fully solves the problem
- State assumptions explicitly instead of silently guessing

## Workflow
1. Classify the task as one of: new-build, feature, bug, refactor, performance, security, design, docs, research
2. Set the risk level with `af-risk-assessment` (R0 safe, R1 standard, R2 critical)
3. Check `.antiforge/failures.md` through `af-session-memory` so known dead ends are not repeated
4. Run `af-project-recon` if the repo is unfamiliar or has not been inspected this session
5. Pick skills using the routing table in `references/routing-table.md`
6. Produce a short plan with `af-project-planning-execution` when the task has 3 or more steps; for R2 pause for user approval and run `af-adversarial-review` first
7. Execute in stages, loading each specialist skill when its stage begins; batch independent reads together (`af-parallel-workflows`)
8. Close with `af-verification-testing` and `af-honest-reporting`

## Quality gates
- [ ] Task type and risk level stated in one line
- [ ] Skills selected and justified in one line each
- [ ] Plan exists before the first edit
- [ ] R2 work had user approval before execution
- [ ] Verification evidence collected before the final report

## Anti-patterns
- Loading every skill for a small task
- Starting to edit before reading the code
- Declaring done without running anything
- Treating a critical change like a typo fix

## Output expectations
A brief preamble (task type, risk level, chosen skills, plan), then the work, then an evidence-based summary.

## Bundled resources
- `references/routing-table.md`

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
