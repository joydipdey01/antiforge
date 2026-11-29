---
name: af-responsive-design
description: "Build layouts that adapt from small phones to large desktops using fluid grids, container queries, relative units, and touch-friendly targets. Use for any layout work."
---

# Responsive Design

> ANTIFORGE v1.1.0 | Category: Design and Experience | Created by Joydip Dey

## Goal
Make every screen usable and elegant at every width and input type.

## Use this skill when
- Creating or fixing layouts
- Mobile-first redesigns
- Cross-device testing

## Do not use this skill when
- Native-only apps

## Operating principles
- Mobile-first, then enhance
- Layouts respond to content and container, not specific devices
- Use relative units, `clamp()`, and intrinsic grid sizing
- Touch targets at least 44 by 44 CSS pixels
- Never rely on hover alone

## Workflow
1. Start from a single-column layout at 360px
2. Add breakpoints where the content breaks, not at device sizes
3. Use CSS grid and flexbox with `minmax()`, `auto-fit`, and `gap`
4. Use container queries for components that live in varied contexts
5. Handle images with `srcset`, `sizes`, and aspect-ratio
6. Test at 320, 768, 1024, and 1440px plus landscape; fix horizontal scroll

## Quality gates
- [ ] No horizontal scroll at any tested width
- [ ] Touch targets sized correctly
- [ ] Text readable without zoom
- [ ] Images responsive

## Anti-patterns
- Fixed pixel widths
- Hiding essential content on mobile
- Viewport-height traps with mobile browser bars

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
