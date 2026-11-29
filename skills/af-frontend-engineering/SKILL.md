---
name: af-frontend-engineering
description: "Build maintainable, performant, accessible front ends: component structure, state management, data fetching, forms, and styling systems. Use for any UI implementation work."
---

# Frontend Engineering

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Write front-end code that is predictable, reusable, and pleasant to maintain.

## Use this skill when
- Building or refactoring UI components
- Choosing state or data-fetching approaches
- Implementing forms, tables, or complex interactions

## Do not use this skill when
- Backend-only work

## Operating principles
- Keep components small and single-purpose
- State lives at the lowest level that needs it; server state is not client state
- Design tokens and shared primitives before one-off styles
- Every interactive element is keyboard-operable
- Measure before optimizing

## Workflow
1. Inspect the existing component library, tokens, and styling method and reuse them
2. Define the component tree and which components own state
3. Fetch data with a cache-aware tool already in the project; model loading and error states
4. Build forms with schema validation and accessible error messages
5. Style with the project's system; avoid inline magic numbers
6. Test behavior with the project's test tools and check in a real browser

## Quality gates
- [ ] Components reuse existing primitives
- [ ] Loading, empty, and error states present
- [ ] Keyboard and screen-reader basics verified
- [ ] No console errors

## Anti-patterns
- Prop drilling through many levels
- Copying server data into local state
- Div-based buttons

## Output expectations
Components, tests, and a note on how to use them.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
