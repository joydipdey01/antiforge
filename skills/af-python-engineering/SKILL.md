---
name: af-python-engineering
description: "Write idiomatic, typed, tested Python: project layout, packaging, virtual environments, type hints, dataclasses, async, CLIs, and web back ends. Use for Python code of any size."
---

# Python Engineering

> ANTIFORGE v1.1.0 | Category: Languages | Created by Joydip Dey

## Goal
Produce Python that is readable, typed, and easy to run and test.

## Use this skill when
- Writing scripts, libraries, CLIs, APIs, or data tools in Python
- Modernizing legacy Python

## Do not use this skill when
- Other languages

## Operating principles
- Use the project's tool for environments and dependencies; pin versions
- Type hints on public functions; run the type checker
- Prefer standard library, then well-maintained packages
- Pure functions and small modules over deep class hierarchies
- Handle errors with specific exceptions, never bare except

## Workflow
1. Detect the interpreter version and dependency tool (`pyproject.toml`, `requirements.txt`, `uv.lock`, `poetry.lock`)
2. Create a clean layout: package, tests, entry point
3. Write functions with types and docstrings that state behavior and errors
4. Use `pathlib`, context managers, and logging instead of print
5. Add tests with `pytest`, including edge cases
6. Run formatter, linter, type checker, and tests

## Quality gates
- [ ] Environment reproducible
- [ ] Public API typed
- [ ] Tests pass
- [ ] No bare except or mutable default arguments

## Anti-patterns
- Global mutable state
- String-built shell commands
- Catching Exception to hide failures

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
