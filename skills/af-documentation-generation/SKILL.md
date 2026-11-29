---
name: af-documentation-generation
description: "Produce accurate, well-structured documentation: READMEs, API references, architecture docs, runbooks, and inline comments, derived from the real code. Use when documenting or when onboarding material is missing."
---

# Documentation Generation

> ANTIFORGE v1.1.0 | Category: Documentation | Created by Joydip Dey

## Goal
Write docs that a new engineer can follow successfully on the first try.

## Use this skill when
- Writing or updating README, guides, API docs, or changelogs
- Onboarding documentation
- Documenting decisions

## Do not use this skill when
- Marketing copy

## Operating principles
- Accurate over comprehensive: verify every command and path you document
- Lead with what the reader wants to do
- Show examples that actually run
- One source of truth; link instead of duplicating
- Keep docs next to the code they describe

## Workflow
1. Identify audience and their top tasks
2. Read the code and run the setup yourself; record exact commands
3. Structure: purpose, quick start, configuration, usage, architecture, troubleshooting, contributing
4. Include runnable examples and expected output
5. Add diagrams in text form (Mermaid) where flow is non-obvious
6. Test the instructions from a clean state; fix any gap

## Quality gates
- [ ] Every command verified
- [ ] Quick start works from scratch
- [ ] No stale references
- [ ] Links resolve

## Anti-patterns
- Documenting intended instead of actual behavior
- Giant walls of text
- Screenshots of text

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
