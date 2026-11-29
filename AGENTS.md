# AGENTS.md: working on the ANTIFORGE repository

ANTIFORGE by Joydip Dey. Copyright © 2026 Joydip Dey. All Rights Reserved.

- Skills live in `skills/af-<name>/SKILL.md`. Frontmatter must contain `name` (equals folder) and `description` (quoted string).
- Add skills with `python tools/new_skill.py`, never by hand-copying another repo's files.
- After any change run: `python tools/build_index.py && python tools/validate.py && python -m unittest discover -s tests`.
- Do not edit `skills.json` or `docs/SKILL_INDEX.md` by hand.
- Keep the credit footer on every original file. Do not add third-party text.
- Do not claim a feature works unless a test or command output shows it.
