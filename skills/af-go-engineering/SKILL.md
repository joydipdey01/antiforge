---
name: af-go-engineering
description: "Write idiomatic, testable Go: package layout, error handling, interfaces, concurrency with goroutines and contexts, table-driven tests, and tooling. Use for Go services, CLIs, and libraries."
---

# Go Engineering

> ANTIFORGE v1.1.0 | Category: Languages | Created by Joydip Dey

## Goal
Produce simple, explicit Go that passes vet, race detection, and tests.

## Use this skill when
- Writing or reviewing Go code
- Building HTTP services or CLIs in Go
- Debugging goroutine leaks or data races

## Do not use this skill when
- Other languages

## Operating principles
- Clear is better than clever; keep packages small and cohesive
- Handle every error; wrap with context using `%w`
- Accept interfaces, return concrete types
- Every goroutine has an owner and a way to stop, driven by `context.Context`
- Table-driven tests with subtests

## Workflow
1. Read `go.mod` for the version and module path
2. Structure code into packages by responsibility, not by layer names
3. Define small interfaces at the consumer side
4. Pass `context.Context` as the first parameter of blocking functions
5. Write table-driven tests; run `go vet ./...`, `go test -race ./...`
6. Profile with `pprof` before optimizing

## Quality gates
- [ ] `go vet` clean
- [ ] Tests pass with `-race`
- [ ] No ignored errors
- [ ] Goroutines have shutdown paths

## Anti-patterns
- Global mutable state
- Panics for normal errors
- Unbounded goroutines

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
