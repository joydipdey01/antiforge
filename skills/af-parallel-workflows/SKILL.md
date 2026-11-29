---
name: af-parallel-workflows
description: "Speed up agentic work by batching independent reads and commands together and by separating roles (explorer, planner, builder, verifier), including parallel workstreams that touch different files. Use when many independent lookups are needed or work splits cleanly."
---

# Parallel Work and Role Separation

> ANTIFORGE v1.1.0 | Category: Agent Operations | Created by Joydip Dey

## Goal
Do independent things at the same time and keep the roles of finding, deciding, building, and checking distinct.

## Use this skill when
- Recon needs several unrelated reads or searches
- Two or more sub-tasks touch different files
- You want an independent check of your own work

## Do not use this skill when
- Steps that depend on each other's output

## Operating principles
- Batch only independent operations; sequence dependent ones
- Separate roles even within one agent: explore read-only, plan before build, verify with fresh eyes
- Parallel workstreams must not edit the same files
- Merge points are explicit, with a conflict check
- The verifier role re-runs checks rather than trusting the builder's report

## Workflow
1. List the operations you need and mark which depend on each other
2. Run all independent reads, searches, and checks in one batch
3. If splitting work, assign file ownership per workstream and define the interface between them
4. Integrate at a named merge point; run the full test suite after merging
5. Switch to the verifier role: re-run checks from a clean state and compare with the builder's claims
6. Record conflicts or surprises

## Quality gates
- [ ] Independent operations were batched
- [ ] No two workstreams edited the same file
- [ ] Full verification ran after merge
- [ ] Verifier checks were re-run, not copied

## Anti-patterns
- Parallelizing dependent steps
- Letting two workstreams edit shared files
- Trusting the builder's summary as verification

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
