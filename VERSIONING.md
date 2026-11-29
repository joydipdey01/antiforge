# Versioning

ANTIFORGE uses Semantic Versioning. The version lives in `VERSION`, is stamped into each skill header, and is mirrored in `skills.json`.

- MAJOR: renamed or removed skills, or changed install layout.
- MINOR: new skills or new bundled resources.
- PATCH: wording fixes, corrections, script bug fixes.

Release steps: update `VERSION`, run `python tools/build_index.py`, update `CHANGELOG.md`, run tests, then `git tag vX.Y.Z`.
Note: the header version in each `SKILL.md` is updated when a skill's content changes; the registry holds the repository version.

Copyright © 2026 Joydip Dey. All Rights Reserved.
