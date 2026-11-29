---
name: af-performance-engineering
description: "Measure and improve performance end to end: Core Web Vitals, bundle size, rendering, network, database queries, and memory. Use when something is slow or before launch."
---

# Performance Engineering

> ANTIFORGE v1.1.0 | Category: Quality | Created by Joydip Dey

## Goal
Find the real bottleneck with measurement and fix it with proportionate changes.

## Use this skill when
- Slow pages, endpoints, or builds
- Preparing for launch or scale
- Reviewing bundle or query cost

## Do not use this skill when
- No performance goal or evidence of a problem

## Operating principles
- Measure first, change second, re-measure third
- Set budgets: LCP, INP, CLS, bundle size, p95 latency
- Network and database usually dominate before CPU
- Reduce work, then defer work, then parallelize work
- Keep a log of changes and their measured effect

## Workflow
1. Establish a baseline with the right tool: Lighthouse, browser performance panel, profiler, or `EXPLAIN`
2. Identify the largest contributor
3. Apply targeted fixes: split bundles, lazy load, optimize images, cache, add indexes, remove N+1 queries
4. Re-measure under the same conditions
5. Keep changes that help and revert those that do not
6. Add a budget check to CI to prevent regression

## Quality gates
- [ ] Baseline and final numbers recorded
- [ ] Each change tied to a measurement
- [ ] Budget guard in place

## Anti-patterns
- Optimizing without profiling
- Caching without invalidation plan
- Micro-benchmarks that ignore real usage

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
