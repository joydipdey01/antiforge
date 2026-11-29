---
name: af-session-memory
description: "Keep lightweight, file-based working notes for a project so decisions, conventions, and failed approaches survive across sessions and are not repeated. Use at the start of work to read notes and whenever you learn something durable or an approach fails."
---

# Session Notes and Failure Memory

> ANTIFORGE v1.1.0 | Category: Agent Operations | Created by Joydip Dey

## Goal
Stop re-learning the same facts and re-trying the same dead ends.

## Use this skill when
- Starting work in a project that may have prior notes
- An approach failed or a command turned out to be wrong
- You discover a convention, command, or constraint worth keeping
- Ending a long session

## Do not use this skill when
- One-off questions with no project

## Operating principles
- Notes are short, dated, and factual; they are not a diary
- Record why, not only what
- Failures are logged with the symptom, the cause if known, and the alternative that worked
- Never store secrets or personal data in notes
- Notes are advisory: verify them against the code before relying on them

## Workflow
1. At session start run `python scripts/notes.py show` to read `.antiforge/notes.md` and `.antiforge/failures.md`
2. Before retrying something that already failed once, run `python scripts/notes.py check <keyword>`
3. When an approach fails, log it with `python scripts/notes.py fail "what was tried" "what happened" "what to do instead"`
4. Log durable facts with `python scripts/notes.py add <category> "fact"` (categories: command, convention, decision, constraint)
5. Prune notes that the code has made stale

## Quality gates
- [ ] Notes read at session start
- [ ] Failures logged with an alternative
- [ ] No secrets stored
- [ ] Stale notes removed

## Anti-patterns
- Logging every small step
- Trusting an old note over the current code
- Committing notes that contain private information

## Output expectations
Updated `.antiforge/` notes, and a mention of any note that changed the plan.

## Bundled resources
- `scripts/notes.py` (ANTIFORGE session notes: tiny file-based memory in .antiforge/ (notes.md and failures.md))

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
