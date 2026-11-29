# Skill Format

Copyright © 2026 Joydip Dey. All Rights Reserved.

ANTIFORGE follows the Antigravity skill layout documented in Google's "Authoring Google Antigravity Skills" codelab.

```text
af-example/
├── SKILL.md        required
├── references/     optional documentation and templates
├── scripts/        optional Python, Bash, or Node helpers
└── assets/         optional static files
```

## Frontmatter
```yaml
---
name: af-example                 # must equal the folder name; lowercase kebab-case
description: "When and why to use this skill."   # the routing text; keep 60-500 chars
---
```
ANTIFORGE quotes the description so colons inside it remain valid YAML. Only `name` and `description` are used, to stay within the documented format.

## Body conventions
See `templates/SKILL.template.md`. Reference bundled files with backticked relative paths (for example `` `references/adr-template.md` ``); the validator checks they exist.

## Locations
- Workspace: `<project>/.agent/skills/`
- Global: `~/.gemini/antigravity/skills/`
