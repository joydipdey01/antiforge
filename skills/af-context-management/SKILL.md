---
name: af-context-management
description: "Use the model's context window deliberately on large codebases and long sessions: read selectively, summarize, checkpoint, and keep critical facts near the top. Use when a task spans many files, many steps, or a long conversation."
---

# Context Management

> ANTIFORGE v1.1.0 | Category: Agent Operations | Created by Joydip Dey

## Goal
Keep the important facts in view and the noise out of it.

## Use this skill when
- Large repositories or long files
- Sessions with many steps or many tool outputs
- Switching between sub-tasks
- Signs of forgetting earlier decisions

## Do not use this skill when
- Small single-file tasks

## Operating principles
- Search before reading: locate the relevant lines, then read them
- Read whole files only when structure matters
- Summarize large outputs into the facts you need and drop the rest
- Write checkpoints that let a fresh session continue the work
- Restate goal, constraints, and decisions at stage boundaries

## Workflow
1. Start with a map: directory listing, entry points, and search for the symbols involved
2. Read targeted ranges instead of entire large files
3. After each stage, write a checkpoint: goal, decisions, files changed, open questions, next step
4. Truncate noisy command output with filters, and keep the exact error lines
5. Move durable facts into notes with `af-session-memory`
6. When context gets long, restate the plan and constraints before continuing

## Quality gates
- [ ] A checkpoint exists at each stage boundary
- [ ] Decisions are not re-litigated by accident
- [ ] Large outputs were filtered
- [ ] Plan and constraints restated after long gaps

## Anti-patterns
- Pasting entire logs
- Reading every file just in case
- Relying on memory of a file from many steps ago instead of re-reading the lines

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
