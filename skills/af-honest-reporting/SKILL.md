---
name: af-honest-reporting
description: "Write final reports that separate what was verified from what was not, quote real command results, and avoid unsupported claims such as should work or looks good. Use when finishing any task or summarizing results."
---

# Honest Evidence-Based Reporting

> ANTIFORGE v1.1.0 | Category: Agent Operations | Created by Joydip Dey

## Goal
Make every claim in a report traceable to evidence, and make gaps visible.

## Use this skill when
- Writing the final summary of any task
- Answering whether something works or is fixed
- Reporting test, build, or audit results

## Do not use this skill when
- Brainstorming or exploratory discussion where no claims about the code are made

## Operating principles
- Describe only results you observed; keep expectations and intentions in a separately labeled line
- A claim without a command and its result is an opinion, label it as one
- Failures and skipped checks are reported before successes
- Numbers are exact: counts, durations, versions
- Lead with the outcome, then the evidence

## Workflow
1. List each claim you want to make (works, fixed, faster, secure, covered)
2. For each, attach the command run and the key line of its output
3. Mark any claim with no evidence as unverified and say why it was not checked
4. Run `python scripts/claim_lint.py report.md` on the draft; fix every flagged phrase
5. Order the report: outcome, evidence table, unverified items, risks, next steps
6. Re-run checks if code changed after the last verification

## Quality gates
- [ ] Every success claim has a command and result
- [ ] Unverified items listed explicitly
- [ ] Claim lint passes
- [ ] Report states the risk level

## Anti-patterns
- Hedging words instead of checking
- Reporting only the passing tests
- Calling a partial run a pass

## Output expectations
A report using the format in `references/report-format.md`.

## Bundled resources
- `references/report-format.md`
- `scripts/claim_lint.py` (ANTIFORGE claim lint: flag unsupported or hedged claims in a draft report)

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
