---
name: af-premium-ui-design
description: "Create distinctive, high-craft interfaces with strong visual hierarchy, a deliberate design system, typography, color, spacing, and motion, avoiding generic template-looking output. Use for any visual front-end work."
---

# Premium UI/UX Design

> ANTIFORGE v1.1.0 | Category: Design and Experience | Created by Joydip Dey

## Goal
Deliver interfaces that look designed by a person with taste, and that are usable.

## Use this skill when
- Building pages, dashboards, landing pages, or components
- Redesigning an existing interface
- The user asks for polished, modern, or premium UI

## Do not use this skill when
- Backend work or strict reproduction of a supplied design

## Operating principles
- Decide the design direction first: audience, tone, one memorable idea
- Hierarchy through size, weight, contrast, and whitespace, not decoration
- Tokens before pixels: a scale for type, space, radius, shadow, and color
- Restrained palette with one accent; verify contrast
- Real content and realistic data, never lorem ipsum in the final design
- Avoid default tells: purple-gradient hero, identical card grids, emoji as icons

## Workflow
1. Write a design brief: audience, mood, three adjectives, references to qualities not to specific sites
2. Define tokens in CSS variables or the project's theme file
3. Pick a type pairing and scale; set line length and rhythm
4. Lay out the page on a grid; establish one clear focal point per screen
5. Design all states: hover, focus, active, disabled, loading, empty, error
6. Add purposeful motion via `af-animation-interaction` and check with `af-accessibility-engineering`
7. Review at mobile and desktop widths; remove anything that does not serve the hierarchy

## Quality gates
- [ ] Design tokens defined and used consistently
- [ ] Contrast meets WCAG AA
- [ ] Every state designed
- [ ] Works at 360px and 1440px
- [ ] Looks specific to the product, not generic

## Anti-patterns
- Gradient and glassmorphism by default
- Five font weights and four fonts
- Centered everything

## Output expectations
Implemented UI plus a short note on the design decisions.

## Bundled resources
- `references/design-tokens.css`

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
