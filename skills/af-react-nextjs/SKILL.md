---
name: af-react-nextjs
description: "Modern React and Next.js practice: server and client components, routing, data fetching, caching, forms and mutations, metadata, and deployment. Use when the project uses React or Next.js."
---

# React and Next.js

> ANTIFORGE v1.1.0 | Category: Frameworks | Created by Joydip Dey

## Goal
Use framework features as designed instead of fighting them.

## Use this skill when
- Working in React, Next.js, Vite-React, or Remix-style apps
- Choosing rendering strategy
- Debugging hydration or caching issues

## Do not use this skill when
- The project uses a different framework

## Operating principles
- Check the installed version and its docs before using an API; conventions change between versions
- Default to server rendering and add client interactivity only where needed
- Keep effects rare: derive values, handle events in handlers
- Colocate data fetching with the component that needs it, with deduplication
- Type everything that crosses a boundary

## Workflow
1. Read `package.json` and the router layout (`app/` or `pages/`) to learn the version and router
2. Decide per route: static, dynamic, or streamed; and per component: server or client
3. Implement data access in server-only modules; validate inputs in actions or route handlers
4. Handle loading and error boundaries per route segment
5. Set metadata, images, and fonts with framework primitives
6. Run type check, lint, and a production build; open the page and watch for hydration warnings

## Quality gates
- [ ] Router and version confirmed from the repo
- [ ] Client components justified
- [ ] Production build passes
- [ ] No hydration warnings

## Anti-patterns
- Marking everything as a client component
- Fetching in effects what the server could fetch
- Using APIs from memory without checking the installed version

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
