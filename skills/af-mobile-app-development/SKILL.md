---
name: af-mobile-app-development
description: "Build mobile apps with React Native or Expo and native conventions: navigation, state, offline behavior, permissions, performance, accessibility, and release builds. Use when the target is iOS or Android."
---

# Mobile App Development

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Ship mobile apps that feel native, work offline where needed, and pass store review.

## Use this skill when
- Building React Native, Expo, or Flutter style mobile apps
- Handling permissions, push notifications, or offline data
- Preparing store releases

## Do not use this skill when
- Web-only projects

## Operating principles
- Design for thumbs, interruptions, and unreliable networks
- Request permissions at the moment of need with a clear reason
- Lists must be virtualized; avoid re-rendering large trees
- Store secrets in secure storage, never in plain local storage
- Test on real devices and small screens

## Workflow
1. Identify the framework, SDK version, and navigation library from the repo
2. Define screens, navigation structure, and offline requirements
3. Implement data layer with caching and retry; show clear loading and error states
4. Add platform-appropriate gestures, safe areas, and keyboard handling
5. Test accessibility: screen reader labels, dynamic type, contrast
6. Build release variants and check app size, startup time, and store requirements

## Quality gates
- [ ] Works with safe areas and keyboard open
- [ ] Offline and error states handled
- [ ] Permissions requested in context
- [ ] Release build tested

## Anti-patterns
- Asking for all permissions at launch
- Rendering long lists without virtualization
- Storing tokens in plain storage

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
