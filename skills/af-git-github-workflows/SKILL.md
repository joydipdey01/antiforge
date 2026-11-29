---
name: af-git-github-workflows
description: "Professional version control: branching, atomic commits, conventional messages, pull requests, reviews, releases, tags, and Actions. Use for repo setup, commits, PRs, and release management."
---

# Git and GitHub Workflows

> ANTIFORGE v1.1.0 | Category: DevOps and Delivery | Created by Joydip Dey

## Goal
Keep history clean, reviewable, and releasable.

## Use this skill when
- Committing or branching
- Opening or reviewing pull requests
- Setting up GitHub Actions or releases
- Recovering from git mistakes

## Do not use this skill when
- No repository involved

## Operating principles
- Small atomic commits that each build and pass tests
- Conventional Commit messages: type, scope, imperative summary
- Never rewrite shared history; never commit secrets
- Pull requests explain why, how it was verified, and risks
- Protect the main branch with required checks

## Workflow
1. Check `git status` and `git diff` before every commit
2. Stage deliberately; commit one logical change at a time
3. Branch names: `feat/`, `fix/`, `docs/`, `chore/` plus a short slug
4. Open PRs with summary, test evidence, and screenshots for UI
5. Tag releases with semantic versions and update the changelog
6. Use `references/github-actions-ci.yml` as a CI starting point

## Quality gates
- [ ] Commits are atomic and described
- [ ] No secrets or large binaries staged
- [ ] PR describes verification
- [ ] CI passes

## Anti-patterns
- Force-pushing shared branches
- Mega-commits titled fix
- Committing build output and `.env` files

## Output expectations
Clean commits, a PR description, and release notes.

## Bundled resources
- `references/github-actions-ci.yml`

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
