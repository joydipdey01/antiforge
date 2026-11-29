---
name: af-accessibility-engineering
description: "Make interfaces usable by everyone: semantic HTML, keyboard support, focus management, ARIA used correctly, color contrast, and screen reader behavior, aligned with WCAG 2.2 AA. Use on all UI work."
---

# Accessibility Engineering

> ANTIFORGE v1.1.0 | Category: Design and Experience | Created by Joydip Dey

## Goal
Meet WCAG 2.2 AA by default and verify it.

## Use this skill when
- Building or reviewing any UI
- Creating forms, modals, menus, or tabs
- Fixing accessibility audit findings

## Do not use this skill when
- Non-visual back-end code

## Operating principles
- Semantic HTML first; ARIA only to fill gaps
- Everything works with the keyboard alone
- Visible focus, logical order, no traps
- Information is never conveyed by color alone
- Labels, names, and error text are programmatic

## Workflow
1. Use landmarks, headings in order, buttons for actions, links for navigation
2. Label every form control; associate errors with `aria-describedby`
3. Manage focus for dialogs, route changes, and dynamic content
4. Check contrast: 4.5:1 for body text, 3:1 for large text and UI components
5. Respect reduced motion and zoom to 200 percent
6. Run an automated checker, then walk the page with keyboard and a screen reader; see `references/a11y-checklist.md`

## Quality gates
- [ ] Keyboard-only walkthrough passes
- [ ] Automated checker has no serious violations
- [ ] Dialogs trap and restore focus
- [ ] Images have meaningful alt or are marked decorative

## Anti-patterns
- Clickable divs
- Placeholder as label
- ARIA that contradicts native semantics

## Output expectations
UI plus the list of checks performed and remaining known issues.

## Bundled resources
- `references/a11y-checklist.md`

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
