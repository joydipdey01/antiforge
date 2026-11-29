---
name: af-animation-interaction
description: "Add purposeful, performant motion and micro-interactions with CSS, the Web Animations API, or animation libraries, including reduced-motion support. Use when adding transitions, scroll effects, or interactive feedback."
---

# Animation and Interaction Design

> ANTIFORGE v1.1.0 | Category: Design and Experience | Created by Joydip Dey

## Goal
Use motion to explain, guide, and delight without hurting performance or accessibility.

## Use this skill when
- Adding transitions, hover, scroll, or page animations
- Building interactive components with feedback
- Choreographing sequences

## Do not use this skill when
- Static content with no interactive need

## Operating principles
- Motion must communicate something: state change, hierarchy, or continuity
- Animate `transform` and `opacity`; avoid layout-triggering properties
- Durations 150 to 300 ms for UI, longer only for storytelling; use easing, not linear
- Always honor `prefers-reduced-motion`
- Stagger and sequence sparingly

## Workflow
1. List which interactions deserve motion and what each should convey
2. Prefer CSS transitions and keyframes; use a library only for complex sequencing or gestures
3. Implement with transform and opacity; use `will-change` only when measured
4. Add a reduced-motion fallback that removes or simplifies movement
5. Test on a throttled CPU in dev tools and check for jank
6. Ensure focus order and content remain usable during and after animation

## Quality gates
- [ ] Reduced-motion path exists
- [ ] No layout thrash in the performance panel
- [ ] Animations have a purpose
- [ ] Interactions remain keyboard accessible

## Anti-patterns
- Animating width, height, or top
- Looping attention-grabbing effects
- Blocking interaction until an animation ends

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
