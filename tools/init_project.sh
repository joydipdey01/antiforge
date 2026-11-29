#!/usr/bin/env bash
# ANTIFORGE project initializer. Copyright (c) 2026 Joydip Dey. All Rights Reserved.
# Usage: tools/init_project.sh /path/to/project
# Copies GEMINI.md and AGENTS.md templates into the project, never overwriting existing files,
# and installs the core skills into the project's .agent/skills.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
[[ $# -eq 1 && -d "$1" ]] || { echo "usage: $0 /path/to/project" >&2; exit 2; }
P="$1"
for f in GEMINI.md AGENTS.md; do
  if [[ -e "$P/$f" ]]; then echo "skip $f (already exists)"; else cp "$ROOT/templates/project/$f" "$P/$f"; echo "created $f"; fi
done
bash "$ROOT/tools/install.sh" --project "$P" \
  --skill af-orchestrator --skill af-risk-assessment --skill af-project-recon --skill af-change-discipline \
  --skill af-verification-testing --skill af-honest-reporting --skill af-session-memory --skill af-root-cause-debugging
