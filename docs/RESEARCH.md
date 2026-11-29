# Research Notes

Copyright © 2026 Joydip Dey. All Rights Reserved.

## What was verified
Source: Google Codelabs, "Authoring Google Antigravity Skills" (developers.google.com/codelabs).
- A skill is a directory-based package with `SKILL.md` and optional scripts, references, and templates.
- `SKILL.md` has YAML frontmatter plus a Markdown body; the agent matches prompts against the `description` field, which implements progressive disclosure.
- Workspace scope: `<workspace-root>/.agent/skills/`. Global scope: `~/.gemini/antigravity/skills/`.
- `AGENTS.md` is a cross-tool instruction file in addition to the Antigravity-specific `GEMINI.md` (per third-party Antigravity integration documentation).
- Community skill collections exist and are used the same way, which confirms the layout and the restart-to-detect behavior.

## Design opportunities identified
1. Many collections are large and flat. ANTIFORGE adds a control layer (orchestrator and routing) so a task loads few skills.
2. Few collections enforce verification. ANTIFORGE makes evidence a gate in every workflow.
3. Skills often lack "do not use" guidance. ANTIFORGE adds it everywhere to reduce false activation.
4. Collections rarely validate themselves. ANTIFORGE ships a validator, registry sync, tests, and CI.
5. Design guidance is often generic. ANTIFORGE's design skills target specific tells of generic AI interfaces and require tokens, states, and accessibility checks.

## What was not done
- Skill content here was written from scratch based on general engineering practice.
- The skills have not yet been loaded in a live Antigravity session by the author of this build; the structure follows the documented format and passes the repository validator.
- Antigravity may add fields or behaviors after this was written. Re-check the official documentation when upgrading.
