#!/usr/bin/env bash
# ANTIFORGE installer for Google Antigravity. Copyright (c) 2026 Joydip Dey. All Rights Reserved.
# Usage:
#   tools/install.sh --global [--skill NAME ...]     -> ~/.gemini/antigravity/skills/
#   tools/install.sh --project DIR [--skill NAME ...] -> DIR/.agent/skills/
#   --target claude installs to .claude/skills or ~/.claude/skills (Claude Code skill folders; not verified by ANTIFORGE tests with a live Claude Code).
#   Add --link to symlink instead of copy; --dry-run to preview; --list to show skills.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT/skills"
TARGET="antigravity"; MODE=""; PROJ=""; LINK=0; DRY=0; LIST=0; PICK=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --global)  MODE="global"; shift;;
    --project) [[ $# -ge 2 ]] || { echo "--project needs a directory" >&2; exit 2; }
               MODE="project"; PROJ="$2"; shift 2;;
    --skill)   [[ $# -ge 2 ]] || { echo "--skill needs a name" >&2; exit 2; }
               PICK+=("$2"); shift 2;;
    --target)  [[ $# -ge 2 && ( "$2" == "antigravity" || "$2" == "claude" ) ]] || { echo "--target must be antigravity or claude" >&2; exit 2; }
               TARGET="$2"; shift 2;;
    --link)    LINK=1; shift;;
    --dry-run) DRY=1; shift;;
    --list)    LIST=1; shift;;
    -h|--help) sed -n '2,7p' "$0"; exit 0;;
    *) echo "unknown option: $1" >&2; exit 2;;
  esac
done
if [[ $LIST -eq 1 ]]; then ls "$SRC"; exit 0; fi
if [[ "$MODE" == "global" ]]; then
  if [[ "$TARGET" == "claude" ]]; then DEST="$HOME/.claude/skills"; else DEST="$HOME/.gemini/antigravity/skills"; fi
elif [[ "$MODE" == "project" ]]; then
  if [[ "$TARGET" == "claude" ]]; then DEST="$PROJ/.claude/skills"; else DEST="$PROJ/.agent/skills"; fi
else DEST=""; fi
[[ -n "$DEST" ]] || { echo "choose --global or --project DIR (see --help)" >&2; exit 2; }
if [[ ${#PICK[@]} -eq 0 ]]; then mapfile -t PICK < <(ls "$SRC"); fi
for n in "${PICK[@]}"; do
  [[ -f "$SRC/$n/SKILL.md" ]] || { echo "unknown skill: $n" >&2; exit 2; }
done
echo "Installing ${#PICK[@]} skill(s) to $DEST"
[[ $DRY -eq 1 ]] || mkdir -p "$DEST"
for n in "${PICK[@]}"; do
  if [[ $DRY -eq 1 ]]; then echo "  would install $n"; continue; fi
  rm -rf "${DEST:?}/$n"
  if [[ $LINK -eq 1 ]]; then ln -s "$SRC/$n" "$DEST/$n"; else cp -R "$SRC/$n" "$DEST/$n"; fi
  echo "  installed $n"
done
echo "Done. Restart your Antigravity agent session so it re-detects skills."
