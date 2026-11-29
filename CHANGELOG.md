# Changelog

All notable changes to ANTIFORGE are documented here. Format follows Keep a Changelog; versions follow Semantic Versioning.
Copyright © 2026 Joydip Dey. All Rights Reserved.

## [1.1.0] - 2026-11-29

### Added
- 13 skills: risk assessment, honest reporting, session memory, adversarial review, context management, parallel workflows, Go, Rust, Supabase and Firebase, mobile apps, UX flows, design system engineering, data visualization (47 total).
- `verify.py` (Node, Python, Go, Rust) with a three-state verdict, `risk_scan.py`, `claim_lint.py`, `notes.py`.
- `evals/` with 8 tasks, a transcript scorer, and sample transcripts.
- Project templates (`GEMINI.md`, `AGENTS.md`), CI gate template, `tools/init_project.sh`, `--target claude` installer option.
- Validator now checks script syntax and credit.

### Changed
- `af-orchestrator` now sets a risk level, checks notes, requires approval for R2 work, and ends with honest reporting.
- `af-verification-testing` bundles `verify.py` and ends in an ANTIFORGE-VERDICT line.
- Tests expanded from 9 to 16.

## [1.0.0] - 2026-11-29

### Added
- 34 original skills across core intelligence, engineering, frameworks, languages, design, quality, security, DevOps, documentation, and research.
- Orchestrator skill with a routing table; verification, debugging, planning, and change-discipline skills.
- Bundled helpers: `recon.py` (repository inventory) and `secret_scan.py` (heuristic secret scanner).
- Tooling: `validate.py`, `build_index.py`, `new_skill.py`, `install.sh`.
- Test suite (9 tests) and GitHub Actions CI.
- Documentation: architecture, skill format, skill selection, research notes, examples.
- Machine-readable registry `skills.json`.
