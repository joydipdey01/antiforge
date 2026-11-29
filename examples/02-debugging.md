# Example: a test that fails only in CI

Prompt: `Use af-root-cause-debugging: tests/orders.test.ts passes locally but fails in CI.`

Expected behavior:
1. Reproduce with the CI command and environment (Node version, timezone, env vars).
2. Compare environments; list hypotheses (timezone, ordering, missing env var, shared state).
3. Prove the cause with a targeted run (for example `TZ=UTC`).
4. Minimal fix; regression test that failed first; no retries added.
5. Report cause, fix, test, residual risk.

Copyright © 2026 Joydip Dey. All Rights Reserved.
