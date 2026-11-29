#!/usr/bin/env python3
"""ANTIFORGE risk scan: rate changed paths as R0, R1, or R2 using path heuristics.
Copyright (c) 2026 Joydip Dey. All Rights Reserved.
Usage:
  python risk_scan.py                 # uses `git diff --name-only HEAD` plus untracked files
  python risk_scan.py --stdin         # read one path per line from standard input
  python risk_scan.py path1 path2     # rate explicit paths
Heuristic only: a starting point for judgment, not a replacement for it. Exit code is always 0.
"""
import re, subprocess, sys

R2 = [r"(^|/)migrations?/", r"\.sql$", r"(^|/)(auth|session|login|permission|rbac|acl)[^/]*", r"(^|/)(payment|billing|checkout|stripe)[^/]*",
      r"(^|/)\.env", r"secret", r"(^|/)(terraform|infra|k8s|helm|deploy)/", r"Dockerfile", r"\.github/workflows/",
      r"\.tf$", r"(^|/)schema\.(prisma|graphql)$", r"firestore\.rules$", r"(^|/)rls[^/]*", r"\.pem$|\.key$"]
R1 = [r"package(-lock)?\.json$", r"(yarn|pnpm)-lock", r"requirements.*\.txt$", r"pyproject\.toml$", r"go\.(mod|sum)$", r"Cargo\.(toml|lock)$",
      r"(^|/)(api|routes|controllers|services|models)/", r"\.(py|js|jsx|ts|tsx|go|rs|java|kt|rb|php|cs)$", r"config"]
R0 = [r"\.(md|txt|rst)$", r"(^|/)docs?/", r"(^|/)(test|tests|__tests__)/", r"\.(test|spec)\.", r"\.(css|scss|svg|png|jpg)$"]

def rate(path):
    p = path.replace("\\", "/")
    for rx in R2:
        if re.search(rx, p, re.I): return 2
    for rx in R0:
        if re.search(rx, p, re.I): return 0
    for rx in R1:
        if re.search(rx, p, re.I): return 1
    return 1

def git_paths():
    try:
        a = subprocess.run(["git", "diff", "--name-only", "HEAD"], capture_output=True, text=True, check=True).stdout
        b = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return [x for x in (a + b).splitlines() if x.strip()]

def main(argv):
    if "--stdin" in argv: paths = [l.strip() for l in sys.stdin if l.strip()]
    elif argv: paths = argv
    else:
        paths = git_paths()
        if paths is None:
            print("not a git repository; pass paths or use --stdin"); return 0
    if not paths:
        print("no changed paths found; rating: R0 (nothing to rate)"); return 0
    rated = sorted(((rate(p), p) for p in paths), reverse=True)
    top = rated[0][0]
    if len(paths) > 15 and top < 2: top = max(top, 1)
    for r, p in rated: print(f"R{r}  {p}")
    print(f"\nOverall: R{top}  ({'safe: act then verify' if top == 0 else 'standard: plan and verify' if top == 1 else 'critical: adversarial review and user approval first'})")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
