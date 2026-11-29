---
name: af-fullstack-delivery
description: "Deliver complete, working full-stack applications end to end: data model, API, UI, auth, validation, errors, tests, and deployment. Use when asked to build an app or feature rather than a demo."
---

# Full-Stack Delivery

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Ship working software with every layer connected, not a front-end mockup with fake data.

## Use this skill when
- Building a web app or major feature
- The request spans UI, API, and storage
- Converting a prototype into a real app

## Do not use this skill when
- Pure UI mockups explicitly requested without a backend

## Operating principles
- Build a thin vertical slice first, then widen
- No fake data in the final path unless clearly labeled seed data
- Validate on the server even if the client validates
- Handle loading, empty, error, and success states in every screen
- Configuration through environment variables with a documented example file

## Workflow
1. Define the data model and the core user flows
2. Implement the vertical slice: schema, API route, UI, wired together
3. Add auth and authorization before adding more features
4. Add validation, error handling, and all UI states
5. Write tests for the critical flow and run the app end to end
6. Add `.env.example`, a README run section, and deployment notes

## Quality gates
- [ ] A user can complete the core flow in the running app
- [ ] Server-side validation exists
- [ ] Secrets are not committed
- [ ] README explains setup in under ten steps

## Anti-patterns
- Hard-coded sample data presented as a feature
- Client-only authorization
- Missing empty and error states

## Output expectations
A runnable app plus setup instructions and test results.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
