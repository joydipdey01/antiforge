---
name: af-baas-supabase-firebase
description: "Build secure apps on Supabase (Postgres, auth, row-level security, storage, edge functions) or Firebase (Auth, Firestore, rules, storage, functions): data modeling, security rules, client and server usage, and key handling. Use when the project uses a hosted backend platform."
---

# Backend-as-a-Service: Supabase and Firebase

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Use hosted backends safely, with security rules enforced where the data lives.

## Use this skill when
- The project uses Supabase or Firebase
- Designing auth, row-level security, or Firestore rules
- Choosing between the two

## Do not use this skill when
- Self-hosted custom back ends with no BaaS

## Operating principles
- The client is untrusted: authorization lives in row-level security policies or security rules, never only in UI code
- Service-role or admin keys never reach the browser
- Model data around real queries; Firestore needs denormalization, Postgres needs constraints and indexes
- Test security rules and policies with tests, not by hope
- Check the current official docs for client API names, they change

## Workflow
1. Confirm which platform and SDK versions the project uses
2. Model data and write the security layer first: RLS policies or Firestore rules
3. Create separate server-only code paths for privileged operations
4. Use environment variables; commit an example file only
5. Write tests for policies and rules, including denied cases
6. Add indexes and verify query cost; set up backups and separate dev and production projects

## Quality gates
- [ ] RLS enabled on every exposed table, or rules cover every collection
- [ ] Admin keys server-side only
- [ ] Denied-access tests exist
- [ ] Dev and production projects are separate

## Anti-patterns
- Disabling RLS to make a query work
- Shipping the service-role key in client code
- Rules that allow all reads and writes

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.
