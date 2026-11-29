# Example: add a feature to an existing app

Prompt: `Use af-orchestrator: add a "forgot password" flow to this Next.js app.`

Expected behavior:
1. Orchestrator classifies as `feature`; selects af-project-recon, af-react-nextjs, af-backend-engineering, af-security-hardening.
2. Recon runs `python scripts/recon.py .`, finds the router, auth library, and test command, and records a baseline test run.
3. Plan: token table migration, request-reset action, email adapter, reset page, tests.
4. Build in stages; security skill requires single-use, expiring, hashed tokens and rate limiting.
5. Verification: tests, build, manual flow in a browser; report lists anything not verified (such as real email delivery).

Copyright © 2026 Joydip Dey. All Rights Reserved.
