---
name: af-change-discipline
description: "Keep edits minimal, scoped, and consistent with the surrounding project: avoid drive-by changes, preserve conventions, and keep naming, structure, and style uniform. Use during every edit."
---

# Change Discipline and Consistency

> ANTIFORGE v1.1.0 | Category: Core Intelligence | Created by Joydip Dey

## Goal
Produce diffs a reviewer can understand in minutes and that fit the codebase.

## Use this skill when
- Editing existing code
- Adding files to an existing project
- Renaming, moving, or deleting anything

## Do not use this skill when
- Throwaway scratch experiments

## Operating principles
- Touch only what the task requires
- Match existing style even if you disagree; propose style changes separately
- Search for every usage before renaming or deleting
- Keep behavior-changing and formatting-only changes in separate commits

## Workflow
1. Before editing, search for existing helpers, components, and patterns to reuse
2. Make the change in the narrowest place that is correct
3. Update all call sites, types, docs, and tests that the change affects
4. Run the formatter configured by the project only
5. Review the diff and revert anything unrelated

## Quality gates
- [ ] No unrelated files changed
- [ ] New code mirrors existing patterns
- [ ] All usages updated

## Anti-patterns
- Reformatting whole files
- Adding a new library for something already available
- Leaving dead code behind a rename

## Output expectations
A focused diff with a summary of why each file changed.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
