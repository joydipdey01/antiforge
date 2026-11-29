<div align="center">

# ANTIFORGE

### The Ultimate Antigravity Skills Ecosystem

**47 original, validated skills that make Google Antigravity plan, reason, code, debug, design, and ship like a senior engineer.**

Created and developed by **Joydip Dey**

Copyright © 2026 Joydip Dey. All Rights Reserved.

</div>

---

## What is ANTIFORGE?

ANTIFORGE is a modular skills repository for [Google Antigravity](https://antigravity.google/). Each skill is a directory with a `SKILL.md` (YAML frontmatter plus Markdown instructions) and optional `references/` and `scripts/`, which is the directory-based skill format Antigravity loads on demand.

It is not a pile of prompts. It is built around one loop that every skill reinforces:

```
understand  ->  plan  ->  change minimally  ->  verify with evidence  ->  report honestly
```

- **Orchestrated.** `af-orchestrator` classifies the task and loads only the specialists needed, keeping context lean.
- **Evidence-driven.** Debugging, testing, and verification skills require reproductions, regression tests, and a report of what was and was not checked.
- **Premium by default.** Design skills push for hierarchy, tokens, accessibility, and purposeful motion instead of generic AI-looking UI.
- **Engineered like software.** A validator, registry, scaffolder, installer, test suite, and CI keep the repository consistent as it grows.
- **Original.** All text, structure, scripts, and tooling were written for this project.

## Quick start

Requirements: Git, Bash (macOS, Linux, WSL, Git Bash), Python 3.8+ for tools. No third-party packages.

```bash
git clone https://github.com/joydipdey01/antiforge.git
cd antiforge

# Preview what would be installed
tools/install.sh --global --dry-run

# Install every skill globally (all projects)
tools/install.sh --global

# Or install into one project (.agent/skills/)
tools/install.sh --project /path/to/your/project

# Or only some skills
tools/install.sh --project . --skill af-orchestrator --skill af-root-cause-debugging

# Claude Code skill folders instead of Antigravity
tools/install.sh --project . --target claude

# Developing ANTIFORGE itself? Symlink so edits apply immediately
tools/install.sh --global --link
```

Restart your Antigravity agent session afterwards so it re-detects skills.

Install locations (per the Antigravity skills documentation):

| Scope | Path |
|---|---|
| Workspace | `<project>/.agent/skills/<skill-name>/SKILL.md` |
| Global | `~/.gemini/antigravity/skills/<skill-name>/SKILL.md` |

Windows without Bash: copy the folders you want from `skills/` into `%USERPROFILE%\.gemini\antigravity\skills\`.

## Using it

Skills activate when your request semantically matches a skill's `description`. You can also name one directly.

```text
Use af-orchestrator: add password reset to this app.
Use af-root-cause-debugging: the checkout test fails only in CI.
Use af-premium-ui-design and af-responsive-design: build a landing page for a coffee roaster.
Use af-security-hardening: review the upload endpoint.
```

More walkthroughs: [`examples/`](examples/). Choosing skills: [`docs/SKILL_SELECTION.md`](docs/SKILL_SELECTION.md).

## Skill catalog

Full index with purposes: [`docs/SKILL_INDEX.md`](docs/SKILL_INDEX.md).

**Agent Operations**

| Skill | What it does |
|---|---|
| `af-adversarial-review` | Adversarial Review and Pre-Mortem |
| `af-context-management` | Context Management |
| `af-honest-reporting` | Honest Evidence-Based Reporting |
| `af-parallel-workflows` | Parallel Work and Role Separation |
| `af-risk-assessment` | Risk Assessment and Checkpoints |
| `af-session-memory` | Session Notes and Failure Memory |

**Core Intelligence**

| Skill | What it does |
|---|---|
| `af-agentic-coding-loop` | Agentic Coding Loop |
| `af-change-discipline` | Change Discipline and Consistency |
| `af-deep-reasoning` | Deep Reasoning |
| `af-orchestrator` | ANTIFORGE Orchestrator |
| `af-project-planning-execution` | Project Planning and Execution |
| `af-project-recon` | Project Reconnaissance |
| `af-root-cause-debugging` | Root Cause Debugging |
| `af-verification-testing` | Verification Before Claiming Done |

**Design and Experience**

| Skill | What it does |
|---|---|
| `af-accessibility-engineering` | Accessibility Engineering |
| `af-animation-interaction` | Animation and Interaction Design |
| `af-data-visualization` | Data Visualization and Dashboards |
| `af-design-system-engineering` | Design System Engineering |
| `af-premium-ui-design` | Premium UI/UX Design |
| `af-responsive-design` | Responsive Design |
| `af-threejs-3d-web` | 3D Web Development |
| `af-ux-flows-information-architecture` | UX Flows and Information Architecture |

**DevOps and Delivery**

| Skill | What it does |
|---|---|
| `af-devops-deployment` | DevOps and Deployment |
| `af-git-github-workflows` | Git and GitHub Workflows |

**Documentation**

| Skill | What it does |
|---|---|
| `af-documentation-generation` | Documentation Generation |

**Engineering**

| Skill | What it does |
|---|---|
| `af-ai-llm-integration` | AI and LLM Integration |
| `af-api-design-integration` | API Design and Integration |
| `af-baas-supabase-firebase` | Backend-as-a-Service: Supabase and Firebase |
| `af-backend-engineering` | Backend Engineering |
| `af-code-optimization-refactoring` | Code Optimization and Refactoring |
| `af-database-architecture` | Database Architecture |
| `af-dependency-management` | Dependency Management |
| `af-error-handling-observability` | Error Handling and Observability |
| `af-frontend-engineering` | Frontend Engineering |
| `af-fullstack-delivery` | Full-Stack Delivery |
| `af-mobile-app-development` | Mobile App Development |
| `af-senior-architect` | Senior Software Architect |

**Frameworks**

| Skill | What it does |
|---|---|
| `af-react-nextjs` | React and Next.js |

**Languages**

| Skill | What it does |
|---|---|
| `af-go-engineering` | Go Engineering |
| `af-python-engineering` | Python Engineering |
| `af-rust-engineering` | Rust Engineering |
| `af-typescript-javascript` | TypeScript and JavaScript |

**Quality**

| Skill | What it does |
|---|---|
| `af-automated-testing-qa` | Automated Testing and QA |
| `af-code-review` | Code Review |
| `af-performance-engineering` | Performance Engineering |

**Research**

| Skill | What it does |
|---|---|
| `af-research-technical-analysis` | Research and Technical Analysis |

**Security**

| Skill | What it does |
|---|---|
| `af-security-hardening` | Security Hardening |

## Bundled tools

| Tool | Purpose |
|---|---|
| `skills/af-verification-testing/scripts/verify.py` | Detects Node, Python, Go, or Rust, runs type check, lint, tests, build, prints an evidence table and `ANTIFORGE-VERDICT: PASS / FAIL / INCOMPLETE` |
| `skills/af-risk-assessment/scripts/risk_scan.py` | Rates changed files R0, R1, or R2 to decide how much process a change needs |
| `skills/af-honest-reporting/scripts/claim_lint.py` | Flags hedged or unsupported claims in a draft report |
| `skills/af-session-memory/scripts/notes.py` | File-based project notes and a failed-approaches log in `.antiforge/` |
| `skills/af-project-recon/scripts/recon.py` | Read-only inventory of languages, manifests, CI, tests, large files |
| `skills/af-security-hardening/scripts/secret_scan.py` | Heuristic scan for committed secrets and risky patterns |
| `evals/score.py` | Scores an agent transcript against the ANTIFORGE behavior rubric (see Evals) |
| `tools/validate.py`, `build_index.py`, `new_skill.py` | Validate, index, and scaffold skills |
| `tools/install.sh`, `tools/init_project.sh` | Install skills; set up a project with `GEMINI.md`, `AGENTS.md`, and core skills |

### The ANTIFORGE operating loop

```
rate risk -> recall notes -> recon -> plan -> (R2: adversarial review + your approval)
          -> build in small steps -> verify with evidence -> honest report -> save notes
```

- **Risk levels.** R0 act, R1 plan and verify, R2 plan, attack your own plan, ask the user, then build.
- **Three-state verdict.** `INCOMPLETE` exists so that "no tests ran" is never reported as a pass.
- **Evals.** `evals/tasks.json` has 8 realistic tasks. Run the same task with and without ANTIFORGE, save each transcript, and compare `python evals/score.py transcript.md`. The scorer is a transparent heuristic over the text, not a model benchmark.

Set up a project in one command:

```bash
tools/init_project.sh /path/to/your/project
```

## Repository layout

```text
antiforge/
├── skills/                 one folder per skill
│   └── af-<name>/
│       ├── SKILL.md        required: frontmatter + instructions
│       ├── references/     optional: checklists, templates
│       └── scripts/        optional: runnable helpers
├── tools/                  validator, indexer, scaffolder, installer, project init
├── evals/                  task corpus, rubric scorer, sample transcripts
├── tests/                  unit and integration tests for the tooling
├── templates/              SKILL.template.md, project GEMINI.md and AGENTS.md, CI gate
├── docs/                   architecture, format, selection, research, index
├── examples/               real-world walkthroughs
├── skills.json             machine-readable registry
├── AGENTS.md               instructions for AI agents working on this repo
└── .github/                CI and issue templates
```

## Extending ANTIFORGE

```bash
python tools/new_skill.py af-my-skill "My Skill" "Engineering" "One or two sentences saying when Antigravity should load this skill."
# fill in the sections, then:
python tools/build_index.py
python tools/validate.py
python -m unittest discover -s tests
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/SKILL_FORMAT.md`](docs/SKILL_FORMAT.md).

## Verification status

Honest status of what has been verified, as of v1.0.0:

- Skill structure follows the format documented in Google's "Authoring Google Antigravity Skills" codelab: directory per skill, `SKILL.md` with YAML `name` and `description`, optional `scripts/` and `references/`.
- `tools/validate.py` passes on all skills (frontmatter, sections, referenced files, script syntax, registry sync), and the test suite (16 tests) covers the validator, registry, installer, scaffolder, every bundled script, and the eval scorer.
- `verify.py` was run on this repository itself and returned `PASS`.
- Not yet verified: live loading inside a running Antigravity instance. Install one skill, restart, and confirm it appears. Please open an issue if behavior differs.

Details in [`docs/RESEARCH.md`](docs/RESEARCH.md).

## License and ownership

ANTIFORGE is created, developed, and owned by **Joydip Dey**.
Copyright © 2026 Joydip Dey. All Rights Reserved. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
Google Antigravity, Gemini, and other third-party names belong to their respective owners; ANTIFORGE is an independent project and is not affiliated with or endorsed by them.
