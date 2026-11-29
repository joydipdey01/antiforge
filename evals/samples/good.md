# Transcript: fix date formatting bug

Risk level: R1 (one module, reversible).

Recon: `python scripts/recon.py .`, `grep -rn formatDate src/`, read src/format.py and tests/test_format.py. `git log --oneline -3` shows the last change touched timezone handling.

Plan
1. Reproduce with `TZ=UTC python -m unittest`
2. Fix `format_date` to use an explicit timezone
3. Add regression test

$ TZ=UTC python -m unittest discover -s tests
Ran 12 tests in 0.04s
FAILED (failures=1)

After the fix:
$ python -m unittest discover -s tests
Ran 13 tests in 0.05s
OK

| Claim | Command | Result |
|---|---|---|
| Tests pass | `python -m unittest discover -s tests` | 13 tests, OK |

Not verified: behavior on Windows locales, because no Windows environment was available.

ANTIFORGE-VERDICT: PASS
