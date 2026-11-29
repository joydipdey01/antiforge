# ANTIFORGE Architecture

Created by Joydip Dey. Copyright © 2026 Joydip Dey. All Rights Reserved.

## Design goals
1. **Lean context.** Antigravity indexes each skill's frontmatter `description` and loads the full body only when relevant. ANTIFORGE keeps descriptions precise and bodies focused so loading one skill does not drag in unrelated guidance.
2. **One purpose per skill.** Overlap is handled by cross-reference (`af-orchestrator` routes), not by duplication.
3. **Checkable behavior.** Each skill has a Workflow whose steps produce evidence, and Quality gates that can be ticked off.
4. **Extensible by tooling.** New skills come from a template, are validated automatically, and are indexed automatically.

## Layers

```mermaid
flowchart TD
  U[User request] --> O[af-orchestrator: classify and route]
  O --> K[Rate risk: af-risk-assessment, recall notes: af-session-memory]
  K --> R[Understand: af-project-recon, af-deep-reasoning]
  R --> P[Plan: af-project-planning-execution, af-senior-architect]
  P --> A[R2 only: af-adversarial-review and user approval]
  A --> B[Build: engineering, framework, language, design skills]
  B --> V[Verify: af-verification-testing, af-automated-testing-qa, af-code-review]
  V --> Rep[af-honest-reporting: evidence-based report]
  B -. failure .-> D[af-root-cause-debugging]
  D --> B
```

| Layer | Skills | Role |
|---|---|---|
| Control | orchestrator, planning, reasoning | Decide what to do and in what order |
| Discipline | recon, change-discipline, agentic loop, verification, debugging | Behavior rules that apply to nearly every task |
| Specialist | architecture, backend, frontend, databases, APIs, security, devops, performance, AI | Domain knowledge loaded on demand |
| Experience | UI design, animation, responsive, accessibility, 3D | Visual and interaction quality |
| Agent operations | risk assessment, adversarial review, honest reporting, session memory, context management, parallel workflows | Control how the agent works across a whole task and across sessions |
| Support | docs, research, code review, dependencies, observability | Communication and decision quality |

## Skill anatomy
`SKILL.md` sections: Goal, Use this skill when, Do not use this skill when, Operating principles, Workflow, Quality gates, Anti-patterns, Output expectations, optional Bundled resources. The explicit "Do not use" section reduces false activation.

## Tooling
- `tools/validate.py` enforces the format (frontmatter, name equals folder, description length, required sections, referenced files exist, credit present, registry in sync).
- `tools/build_index.py` derives `skills.json` and `docs/SKILL_INDEX.md` from the skills, so the registry cannot drift.
- `tools/install.sh` copies or symlinks into workspace or global scope.
- CI runs the index check, validator, and tests on every push and pull request.

## Known limitations
- Skill activation is up to the Antigravity agent's semantic matching; descriptions are written to help, not to force it.
- Skills guide behavior; they do not guarantee it. Verification still depends on the agent actually running commands.
- Framework-specific advice tells the agent to check installed versions, because APIs change quickly.
