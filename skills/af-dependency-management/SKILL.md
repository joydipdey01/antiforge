---
name: af-dependency-management
description: "Choose, add, update, and remove dependencies responsibly: vetting, version pinning, lockfiles, audits, license checks, and upgrade strategies. Use when touching package manifests."
---

# Dependency Management

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Keep the dependency tree small, current, secure, and reproducible.

## Use this skill when
- Adding or upgrading a package
- Resolving version conflicts
- Auditing vulnerabilities or licenses

## Do not use this skill when
- No manifest changes involved

## Operating principles
- Every dependency is a liability: justify each
- Prefer maintained, widely used, well-licensed packages
- Commit lockfiles; use the project's package manager only
- Upgrade in small batches with tests between
- Remove unused packages

## Workflow
1. Check whether the standard library or an existing dependency already solves it
2. Vet the candidate: maintenance, issues, size, license, security history
3. Install with the project's tool; pin per project convention
4. Run tests and build; check bundle impact
5. Run the ecosystem audit command and review results
6. Document why the dependency exists if not obvious

## Quality gates
- [ ] Lockfile updated and committed
- [ ] License compatible
- [ ] Audit run
- [ ] Bundle impact checked

## Anti-patterns
- Adding a package for a ten-line function
- Mixing package managers
- Ignoring peer dependency warnings

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
