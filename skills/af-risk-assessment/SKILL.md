---
name: af-risk-assessment
description: "Rate a change by blast radius and reversibility (R0 safe, R1 standard, R2 critical) and apply the matching amount of process, including a user checkpoint for critical work. Use before starting any task that could be hard to undo, such as auth, schema, deletion, deployment, or dependency changes."
---

# Risk Assessment and Checkpoints

> ANTIFORGE v1.1.0 | Category: Agent Operations | Created by Joydip Dey

## Goal
Match the amount of care to what could go wrong, so small tasks stay fast and dangerous ones never ship unreviewed.

## Use this skill when
- Starting any non-trivial task
- The change touches auth, payments, migrations, infrastructure, secrets, or deletes data
- You are unsure whether to ask the user first

## Do not use this skill when
- A clearly trivial edit such as fixing a typo in a comment

## Operating principles
- Score blast radius (who and what breaks) and reversibility (how fast it can be undone) separately
- When unsure, rate one level higher
- Reversible and local work proceeds without asking; irreversible or shared-state work stops for approval
- Approval is requested once, with the plan, risks, and rollback in one message
- Never perform destructive actions on production data by assumption

## Workflow
1. Run `python scripts/risk_scan.py` on the planned or actual changed paths (reads `git diff --name-only` by default) to get a first rating
2. Adjust by judgment using `references/risk-matrix.md`
3. R0: act, then verify
4. R1: recon, plan, build, verify
5. R2: recon, plan, adversarial review, show the user the plan with rollback steps, wait for approval, build in small steps, verify twice
6. Record the rating in the plan and in the final report

## Quality gates
- [ ] Rating stated with a one-line reason
- [ ] R2 work had explicit approval
- [ ] Rollback path written for R2
- [ ] Backups or dry runs used before destructive operations

## Anti-patterns
- Asking permission for trivial reversible edits
- Proceeding on critical changes because the user seems in a hurry
- Stacking several risky changes in one step

## Output expectations
A risk rating, the reason, and the process applied.

## Bundled resources
- `references/risk-matrix.md`
- `scripts/risk_scan.py` (ANTIFORGE risk scan: rate changed paths as R0, R1, or R2 using path heuristics)

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
