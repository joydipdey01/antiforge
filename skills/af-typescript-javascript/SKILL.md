---
name: af-typescript-javascript
description: "Strict, modern TypeScript and JavaScript: type modeling, async patterns, module structure, runtime validation, tooling, and Node.js services. Use for any JS or TS code."
---

# TypeScript and JavaScript

> ANTIFORGE v1.1.0 | Category: Languages | Created by Joydip Dey

## Goal
Write type-safe code that stays correct at runtime boundaries.

## Use this skill when
- Writing or refactoring JS or TS
- Fixing type errors
- Setting up tooling or modules

## Do not use this skill when
- Other languages

## Operating principles
- Enable strict mode; avoid `any` and unchecked casts
- Model states with discriminated unions rather than boolean flags
- Types vanish at runtime: validate external data with a schema
- Handle promises explicitly; never leave floating promises
- Prefer small pure modules with named exports

## Workflow
1. Read `tsconfig.json`, module system, and lint rules
2. Define types close to the data they describe; derive types from schemas where possible
3. Write async code with `async/await`, timeouts, and cancellation where relevant
4. Handle errors with typed results or well-defined exceptions
5. Run type check, lint, and tests; fix causes, not with suppressions

## Quality gates
- [ ] Strict type check passes
- [ ] No new `any` or ts-ignore without a reason
- [ ] External data validated
- [ ] No floating promises

## Anti-patterns
- Casting to silence errors
- Mixing module systems
- Mutating shared objects

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
