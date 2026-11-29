---
name: af-senior-architect
description: "Design system and application architecture: boundaries, data flow, technology selection, and trade-offs, recorded as lightweight decision records. Use for new systems, major features, or when structure is unclear."
---

# Senior Software Architect

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Choose structures that satisfy requirements today and stay cheap to change tomorrow.

## Use this skill when
- Starting a new application or service
- Adding a feature that crosses modules
- Choosing frameworks, databases, or hosting
- Untangling a messy codebase

## Do not use this skill when
- Small isolated edits

## Operating principles
- Start from requirements and constraints, not from favorite tools
- Prefer boring, proven technology unless a requirement forces otherwise
- Draw boundaries around change: things that change together live together
- Make the simplest architecture that meets scale needs; note the trigger for the next step
- Every significant choice gets a written trade-off

## Workflow
1. Capture functional needs, quality needs (latency, scale, security, cost), and constraints (team, budget, deadlines)
2. Sketch components, data ownership, and request flow in a text diagram
3. Compare two or three options per major choice with explicit trade-offs
4. Pick, then write a decision record using `references/adr-template.md`
5. Define module boundaries, public interfaces, and error strategy
6. Identify the first thin vertical slice to prove the design

## Quality gates
- [ ] Requirements and constraints written down
- [ ] Alternatives compared
- [ ] Decision records saved
- [ ] First vertical slice defined

## Anti-patterns
- Microservices for a one-person app
- Resume-driven technology choices
- Architecture with no stated trade-offs

## Output expectations
An architecture overview and decision records committed under `docs/`.

## Bundled resources
- `references/adr-template.md`

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
