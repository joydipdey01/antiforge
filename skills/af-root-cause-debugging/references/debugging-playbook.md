# Debugging Playbook

1. Reproduce: exact steps, inputs, environment.
2. Minimize: remove everything not needed to fail.
3. Read: full error, first project-code frame, recent changes (`git log -p`, `git bisect`).
4. Hypothesize: rank causes; write the observation that would refute each.
5. Test one hypothesis at a time with logs, assertions, or a debugger.
6. Prove: show the cause explains every symptom.
7. Fix minimally; add a regression test that failed first.
8. Remove instrumentation; run the full suite.

Common causes to check: stale cache or build, wrong environment variable, off-by-one, async ordering, mutated shared state, timezone or encoding, version mismatch, null or undefined from an unchecked boundary.

---
ANTIFORGE. Copyright © 2026 Joydip Dey. All Rights Reserved.
