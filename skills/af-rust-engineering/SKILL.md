---
name: af-rust-engineering
description: "Write safe, idiomatic Rust: ownership and borrowing, error handling with Result, traits, async with a runtime, cargo workspaces, testing, and clippy discipline. Use for Rust applications and libraries."
---

# Rust Engineering

> ANTIFORGE v1.1.0 | Category: Languages | Created by Joydip Dey

## Goal
Produce Rust that compiles cleanly, is clippy-clean, and models errors in types.

## Use this skill when
- Writing or reviewing Rust code
- Fighting the borrow checker
- Designing crate and module structure

## Do not use this skill when
- Other languages

## Operating principles
- Let the type system carry invariants
- Return `Result` and use `?`; reserve `unwrap` for provable cases or tests
- Prefer borrowing and iterators over cloning when it keeps code clear
- Keep unsafe blocks tiny, justified, and documented
- Run clippy and treat warnings as defects

## Workflow
1. Read `Cargo.toml` for edition, features, and dependencies
2. Model domain types so invalid states are unrepresentable
3. Define a crate error type with `thiserror` or equivalent; avoid stringly errors
4. Write unit tests beside code and integration tests under `tests/`
5. Run `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test`
6. Benchmark before micro-optimizing

## Quality gates
- [ ] `cargo clippy` clean
- [ ] Tests pass
- [ ] No unexplained `unwrap` or `unsafe`
- [ ] Public items documented

## Anti-patterns
- Cloning everywhere to appease the borrow checker
- Stringly typed errors
- Large unsafe blocks

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
