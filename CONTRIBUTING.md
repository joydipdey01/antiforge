# Contributing to ANTIFORGE

Thank you for helping. ANTIFORGE is created and owned by Joydip Dey; contributions are accepted under section 4 of the [LICENSE](LICENSE).

## Rules for new skills
1. One clear purpose. If it overlaps a skill that exists, extend that skill instead.
2. Original work only. Do not paste text or files from other repositories.
3. The `description` is the router: say what the skill does and when to use it (60 to 500 characters).
4. Every workflow step must produce something checkable. No placeholder text.
5. Any file referenced from `SKILL.md` must exist. Scripts must run, be dependency-free where possible, and have a test.
6. Keep the credit footer: `Copyright © 2026 Joydip Dey. All Rights Reserved.` (kept on all original files).
7. Do not claim a capability you have not verified.

## Workflow
```bash
git checkout -b feat/af-my-skill
python tools/new_skill.py af-my-skill "My Skill" "Engineering" "Description..."
# edit skills/af-my-skill/SKILL.md
python tools/build_index.py
python tools/validate.py
python -m unittest discover -s tests
git commit -m "feat(skills): add af-my-skill"
```
Open a pull request describing the problem the skill solves and how you tested it.

## Commit style
Conventional Commits: `feat`, `fix`, `docs`, `chore`, `test`, with a scope such as `skills` or `tools`.
