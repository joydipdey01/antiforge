---
name: af-devops-deployment
description: "Containerize, configure, deploy, and operate applications: Dockerfiles, environment management, CI/CD, hosting choices, health checks, rollbacks, and monitoring. Use when preparing to ship or run software."
---

# DevOps and Deployment

> ANTIFORGE v1.1.0 | Category: DevOps and Delivery | Created by Joydip Dey

## Goal
Make deployments repeatable, observable, and reversible.

## Use this skill when
- Writing Dockerfiles or compose files
- Setting up CI/CD
- Deploying to a platform
- Adding monitoring and rollback plans

## Do not use this skill when
- Pure local development

## Operating principles
- Everything reproducible from code: build, config, and infrastructure
- Twelve-factor configuration via environment variables
- Small images, non-root users, pinned base versions
- Every deploy has a health check and a rollback path
- Observe before you need to: logs, metrics, alerts

## Workflow
1. Identify runtime, build command, start command, and required environment variables
2. Write a multi-stage Dockerfile with a non-root user and `.dockerignore`
3. Add CI: install, lint, test, build, and scan
4. Choose hosting to fit needs; document steps for the chosen platform
5. Add health and readiness endpoints; define rollback steps
6. Document the runbook: deploy, rollback, and common failures

## Quality gates
- [ ] Build works from a clean checkout
- [ ] No secrets in images or logs
- [ ] Health check present
- [ ] Rollback documented

## Anti-patterns
- Latest tags for base images
- Running as root
- Manual undocumented deploy steps

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
