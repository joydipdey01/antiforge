#!/usr/bin/env python3
"""ANTIFORGE claim lint: flag unsupported or hedged claims in a draft report.
Copyright (c) 2026 Joydip Dey. All Rights Reserved.
Usage: python claim_lint.py report.md     (or pipe text on stdin)
Exit code 1 if any line is flagged. Heuristic: it finds wording that usually signals missing evidence.
"""
import re, sys

HEDGES = [r"\bshould (?:work|pass|be fine|be ok|fix)\b", r"\bprobably\b", r"\bi (?:believe|think|assume)\b",
          r"\blooks? (?:good|correct|fine|right)\b", r"\bseems? to (?:work|pass)\b", r"\bmost likely\b",
          r"\btook the opportunity to\b", r"\bshould be (?:good|safe)\b"]
CLAIMS = [r"\ball tests? pass(?:ed|es)?\b", r"\bit works\b", r"\b(?:is|are) fixed\b", r"\bno regressions?\b",
          r"\bfully (?:tested|verified)\b", r"\bsecure\b", r"\bfaster\b"]
EVIDENCE = re.compile(r"(`[^`]+`|\b\d+\s*(?:passed|failed|ms|s|seconds|tests?)\b|exit code|\$ |VERDICT)", re.I)

def lint(text):
    issues = []
    for n, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        for rx in HEDGES:
            if re.search(rx, low): issues.append((n, "hedge", line.strip()))
        for rx in CLAIMS:
            if re.search(rx, low) and not EVIDENCE.search(line):
                issues.append((n, "claim without evidence on the same line", line.strip()))
    return issues

def main():
    text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    issues = lint(text)
    for n, kind, line in issues: print(f"line {n}: {kind}: {line}")
    print(f"{len(issues)} issue(s)")
    return 1 if issues else 0

if __name__ == "__main__":
    sys.exit(main())
