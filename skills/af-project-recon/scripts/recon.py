#!/usr/bin/env python3
"""ANTIFORGE project recon: fast read-only inventory of a repository.
Copyright (c) 2026 Joydip Dey. All Rights Reserved.
Usage: python recon.py [repo-root]
"""
import os, sys, json
from collections import Counter

SKIP = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next", ".idea", ".vscode", "target"}
MANIFESTS = ["package.json", "pyproject.toml", "requirements.txt", "Pipfile", "go.mod", "Cargo.toml",
             "pom.xml", "build.gradle", "composer.json", "Gemfile", "Dockerfile", "docker-compose.yml"]
LOCKS = ["package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lockb", "poetry.lock", "uv.lock", "Cargo.lock", "go.sum"]
AGENT_FILES = ["AGENTS.md", "GEMINI.md", "CLAUDE.md"]
EXT = {".py": "Python", ".js": "JavaScript", ".jsx": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript",
       ".go": "Go", ".rs": "Rust", ".java": "Java", ".kt": "Kotlin", ".rb": "Ruby", ".php": "PHP",
       ".cs": "C#", ".c": "C", ".cpp": "C++", ".html": "HTML", ".css": "CSS", ".scss": "SCSS", ".sql": "SQL"}

def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    if not os.path.isdir(root):
        print(f"error: not a directory: {root}", file=sys.stderr); return 2
    langs, found, big, tests, ci = Counter(), [], [], 0, []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP]
        rel = os.path.relpath(d, root)
        if rel.startswith(".github" + os.sep + "workflows") or rel == ".github/workflows":
            ci += [os.path.join(rel, f) for f in files]
        for f in files:
            p = os.path.join(d, f)
            ext = os.path.splitext(f)[1].lower()
            if ext in EXT: langs[EXT[ext]] += 1
            if f in MANIFESTS + LOCKS + AGENT_FILES: found.append(os.path.relpath(p, root))
            if "test" in f.lower() or "spec" in f.lower(): tests += 1
            try:
                if os.path.getsize(p) > 500_000: big.append(os.path.relpath(p, root))
            except OSError:
                pass
    scripts = {}
    pj = os.path.join(root, "package.json")
    if os.path.isfile(pj):
        try:
            with open(pj, encoding="utf-8") as fh: scripts = json.load(fh).get("scripts", {})
        except (OSError, ValueError):
            pass
    print(f"# Recon: {root}\n")
    print("Languages (by file count):", ", ".join(f"{k} {v}" for k, v in langs.most_common()) or "none detected")
    print("Manifests, locks, agent files:", ", ".join(sorted(found)) or "none")
    print("npm scripts:", ", ".join(f"{k}" for k in scripts) or "n/a")
    print("Test-like files:", tests)
    print("CI workflows:", ", ".join(ci) or "none")
    print("Large files (>500KB):", ", ".join(big[:10]) or "none")
    return 0

if __name__ == "__main__":
    sys.exit(main())
