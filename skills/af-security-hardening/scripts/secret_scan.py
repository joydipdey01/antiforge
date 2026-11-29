#!/usr/bin/env python3
"""ANTIFORGE secret and risky-pattern scanner (defensive, heuristic, read-only).
Copyright (c) 2026 Joydip Dey. All Rights Reserved.
Usage: python secret_scan.py [path]    Exit code 1 if findings exist.
Heuristics only: review every finding by hand; absence of findings is not proof of safety.
"""
import os, re, sys

SKIP = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next"}
RULES = [
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[0-9A-Za-z]{36,}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[0-9A-Za-z-]{10,}\b")),
    ("generic secret assignment", re.compile(r"(?i)\b(?:api[_-]?key|secret|passwd|password|token)\b\s*[:=]\s*[\"'][^\"'\s]{12,}[\"']")),
    ("SQL built by string formatting", re.compile(r"(?i)\b(?:execute|query)\s*\(\s*f?[\"'].*\b(?:select|insert|update|delete)\b.*(?:\{|%s|\+)")),
    ("eval of dynamic input", re.compile(r"\beval\s*\(")),
    ("TLS verification disabled", re.compile(r"(?i)verify\s*=\s*False|rejectUnauthorized\s*:\s*false")),
]
TEXT_EXT = {"", ".py", ".js", ".jsx", ".ts", ".tsx", ".json", ".env", ".yml", ".yaml", ".toml", ".ini", ".cfg",
            ".sh", ".md", ".html", ".php", ".rb", ".go", ".java", ".cs", ".rs", ".txt", ".sql"}

def scan(root):
    hits = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP]
        for f in files:
            p = os.path.join(d, f)
            if os.path.splitext(f)[1].lower() not in TEXT_EXT and not f.startswith(".env"): continue
            try:
                with open(p, encoding="utf-8", errors="ignore") as fh:
                    for n, line in enumerate(fh, 1):
                        if len(line) > 2000: continue
                        for name, rx in RULES:
                            if rx.search(line): hits.append((p, n, name))
            except OSError:
                pass
    return hits

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    if not os.path.exists(root):
        print(f"error: path not found: {root}", file=sys.stderr); return 2
    hits = scan(root)
    for p, n, name in hits: print(f"{p}:{n}: {name}")
    print(f"\n{len(hits)} finding(s). Heuristic scan: review manually.")
    return 1 if hits else 0

if __name__ == "__main__":
    sys.exit(main())
