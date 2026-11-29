---
name: af-design-system-engineering
description: "Build and maintain a component library and token system: naming, theming and dark mode, variants, documentation, accessibility contracts, and versioning. Use when a UI needs consistency across many screens or teams."
---

# Design System Engineering

> ANTIFORGE v1.1.0 | Category: Design and Experience | Created by Joydip Dey

## Goal
Create reusable, accessible, themeable components that keep a product visually and behaviorally consistent.

## Use this skill when
- Building a component library or shared UI package
- Introducing theming or dark mode
- Cleaning up inconsistent UI

## Do not use this skill when
- A single page with no reuse

## Operating principles
- Tokens first: color, type, space, radius, shadow, motion
- Components expose a small, consistent API with variants instead of many one-off props
- Accessibility behavior is part of the component contract
- Document each component with usage, states, and dos and don'ts
- Version changes and note breaking ones

## Workflow
1. Audit existing UI for repeated patterns and inconsistencies
2. Define tokens with semantic names, for example `color-text-muted`, mapped to raw values per theme
3. Build primitives first: button, input, dialog, menu; then compose
4. Implement states, sizes, and variants, and test keyboard and screen reader behavior
5. Document with live examples; add visual regression tests where possible
6. Publish with semantic versioning and a changelog

## Quality gates
- [ ] Tokens are semantic and themeable
- [ ] Each component handles all states
- [ ] Accessibility tests exist
- [ ] Documentation shows usage

## Anti-patterns
- Components with dozens of boolean props
- Hard-coded colors inside components
- Undocumented breaking changes

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
