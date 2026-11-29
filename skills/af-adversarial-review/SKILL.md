---
name: af-adversarial-review
description: "Attack your own plan or change before shipping: run a pre-mortem, look for edge cases, security holes, concurrency problems, migration hazards, and missing rollback. Use for high-risk work, architecture decisions, and before presenting any plan for approval."
---

# Adversarial Review and Pre-Mortem

> ANTIFORGE v1.1.0 | Category: Agent Operations | Created by Joydip Dey

## Goal
Find the flaw before the user or production does.

## Use this skill when
- R2 changes
- Before asking the user to approve a plan
- Architecture or data-model decisions
- After a surprisingly easy solution to a hard problem

## Do not use this skill when
- Trivial R0 edits

## Operating principles
- Assume the plan fails and explain how
- Attack from several angles, not one
- Each finding gets a severity and a concrete mitigation or a conscious acceptance
- Review your own work as a skeptical stranger would
- Stop when new attack angles find nothing, not after a fixed count

## Workflow
1. State the plan or change in three sentences
2. Run the pre-mortem: it is six months later and this failed, what happened?
3. Walk the angles in `references/attack-angles.md`: inputs, state, scale, failure, security, operations, people
4. Rank findings by likelihood times impact
5. Change the plan to address high findings; document accepted risks
6. Present the surviving risks and mitigations with the plan

## Quality gates
- [ ] At least five angles considered
- [ ] High findings addressed or consciously accepted
- [ ] Rollback path exists
- [ ] Accepted risks written down

## Anti-patterns
- Praise-only reviews
- Listing risks with no mitigation
- Only reviewing the happy path

## Output expectations
A short findings table: angle, risk, severity, mitigation.

## Bundled resources
- `references/attack-angles.md`

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
