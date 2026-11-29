"""ANTIFORGE tests. Copyright (c) 2026 Joydip Dey. All Rights Reserved.
Run: python -m unittest discover -s tests -v
"""
import json, os, subprocess, sys, tempfile, unittest, shutil

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import validate

def run(*args, **kw):
    return subprocess.run(list(args), capture_output=True, text=True, **kw)

class RepoTests(unittest.TestCase):
    def test_repo_validates(self):
        r = run(sys.executable, os.path.join(ROOT, "tools", "validate.py"), ROOT)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_registry_matches_skills(self):
        reg = json.load(open(os.path.join(ROOT, "skills.json"), encoding="utf-8"))
        names = sorted(os.listdir(os.path.join(ROOT, "skills")))
        self.assertEqual(sorted(s["name"] for s in reg["skills"]), names)

    def test_frontmatter_parser(self):
        fm, body = validate.parse_frontmatter('---\nname: x\ndescription: "a: b"\n---\nBody')
        self.assertEqual(fm["description"], "a: b")
        self.assertEqual(body, "Body")

    def test_validator_catches_bad_skill(self):
        with tempfile.TemporaryDirectory() as t:
            d = os.path.join(t, "bad-skill"); os.makedirs(d)
            open(os.path.join(d, "SKILL.md"), "w").write("---\nname: other\ndescription: short\n---\n# X\n")
            errs = validate.validate_skill(d, "bad-skill")
            self.assertTrue(any("does not match" in e for e in errs))
            self.assertTrue(any("missing section" in e for e in errs))

    def test_recon_script_runs(self):
        r = run(sys.executable, os.path.join(ROOT, "skills", "af-project-recon", "scripts", "recon.py"), ROOT)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Python", r.stdout)

    def test_secret_scanner_detects_and_passes(self):
        scan = os.path.join(ROOT, "skills", "af-security-hardening", "scripts", "secret_scan.py")
        with tempfile.TemporaryDirectory() as t:
            clean = run(sys.executable, scan, t)
            self.assertEqual(clean.returncode, 0)
            open(os.path.join(t, "cfg.py"), "w").write('api_key = "abcdef1234567890abcd"\n')
            dirty = run(sys.executable, scan, t)
            self.assertEqual(dirty.returncode, 1)
            self.assertIn("generic secret assignment", dirty.stdout)

    def test_installer_project_and_dry_run(self):
        with tempfile.TemporaryDirectory() as t:
            sh = os.path.join(ROOT, "tools", "install.sh")
            r = run("bash", sh, "--project", t, "--skill", "af-orchestrator", "--dry-run")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertFalse(os.path.exists(os.path.join(t, ".agent")))
            r = run("bash", sh, "--project", t, "--skill", "af-orchestrator", "--skill", "af-project-recon")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(os.path.isfile(os.path.join(t, ".agent", "skills", "af-orchestrator", "SKILL.md")))
            self.assertTrue(os.path.isfile(os.path.join(t, ".agent", "skills", "af-project-recon", "scripts", "recon.py")))

    def test_installer_rejects_unknown_skill(self):
        with tempfile.TemporaryDirectory() as t:
            r = run("bash", os.path.join(ROOT, "tools", "install.sh"), "--project", t, "--skill", "nope")
            self.assertEqual(r.returncode, 2)

    def test_scaffold_creates_valid_structure(self):
        with tempfile.TemporaryDirectory() as t:
            shutil.copytree(ROOT, os.path.join(t, "r"), ignore=shutil.ignore_patterns(".git"))
            r = run(sys.executable, os.path.join(t, "r", "tools", "new_skill.py"), "af-demo-skill", "Demo", "Quality",
                    "A demonstration skill used only by the test suite to confirm that scaffolding works end to end.")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(os.path.isfile(os.path.join(t, "r", "skills", "af-demo-skill", "SKILL.md")))



def script(skill, name):
    return os.path.join(ROOT, "skills", skill, "scripts", name)


class SkillScriptTests(unittest.TestCase):
    def test_risk_scan_levels(self):
        r = subprocess.run([sys.executable, script("af-risk-assessment", "risk_scan.py"), "--stdin"],
                           input="db/migrations/001_add.sql\nREADME.md\n", capture_output=True, text=True)
        self.assertIn("R2  db/migrations/001_add.sql", r.stdout)
        self.assertIn("R0  README.md", r.stdout)
        self.assertIn("Overall: R2", r.stdout)
        r = subprocess.run([sys.executable, script("af-risk-assessment", "risk_scan.py"), "docs/guide.md"], capture_output=True, text=True)
        self.assertIn("Overall: R0", r.stdout)

    def test_claim_lint(self):
        lint = script("af-honest-reporting", "claim_lint.py")
        with tempfile.TemporaryDirectory() as t:
            bad = os.path.join(t, "bad.md"); open(bad, "w").write("This should work and all tests pass.\n")
            good = os.path.join(t, "good.md"); open(good, "w").write("Ran `pytest -q`: 12 passed in 0.3s. all tests pass per that run.\n")
            self.assertEqual(run(sys.executable, lint, bad).returncode, 1)
            self.assertEqual(run(sys.executable, lint, good).returncode, 0)

    def test_notes_roundtrip_and_secret_refusal(self):
        n = script("af-session-memory", "notes.py")
        with tempfile.TemporaryDirectory() as t:
            env = dict(os.environ, ANTIFORGE_NOTES_DIR=os.path.join(t, "n"))
            def go(*a): return subprocess.run([sys.executable, n, *a], capture_output=True, text=True, env=env)
            self.assertEqual(go("add", "command", "run tests with make test").returncode, 0)
            self.assertEqual(go("fail", "retry build", "OOM", "raise memory").returncode, 0)
            self.assertIn("retry build", go("check", "build").stdout)
            self.assertIn("make test", go("show").stdout)
            self.assertEqual(go("add", "decision", "password = hunter2hunter2").returncode, 2)

    def test_verify_verdicts(self):
        v = script("af-verification-testing", "verify.py")
        with tempfile.TemporaryDirectory() as t:
            r = run(sys.executable, v, t)
            self.assertEqual(r.returncode, 3, r.stdout)
            self.assertIn("ANTIFORGE-VERDICT: INCOMPLETE", r.stdout)
            os.makedirs(os.path.join(t, "tests"))
            open(os.path.join(t, "tests", "test_ok.py"), "w").write("import unittest\nclass T(unittest.TestCase):\n    def test_a(self): self.assertTrue(True)\n")
            r = run(sys.executable, v, t)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("ANTIFORGE-VERDICT: PASS", r.stdout)
            self.assertIn("PLANNED", run(sys.executable, v, t, "--dry-run").stdout)
            open(os.path.join(t, "tests", "test_bad.py"), "w").write("import unittest\nclass T(unittest.TestCase):\n    def test_b(self): self.assertTrue(False)\n")
            r = run(sys.executable, v, t)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("ANTIFORGE-VERDICT: FAIL", r.stdout)
            self.assertEqual(json.loads(run(sys.executable, v, t, "--json").stdout)["verdict"], "FAIL")

    def test_eval_scorer_separates_good_from_bad(self):
        sc = os.path.join(ROOT, "evals", "score.py")
        good = run(sys.executable, sc, os.path.join(ROOT, "evals", "samples", "good.md"))
        bad = run(sys.executable, sc, os.path.join(ROOT, "evals", "samples", "bad.md"))
        self.assertEqual(good.returncode, 0, good.stdout)
        self.assertEqual(bad.returncode, 2, bad.stdout)

    def test_eval_tasks_well_formed(self):
        data = json.load(open(os.path.join(ROOT, "evals", "tasks.json"), encoding="utf-8"))
        ids = [t["id"] for t in data["tasks"]]
        self.assertEqual(len(ids), len(set(ids)))
        for t in data["tasks"]:
            self.assertTrue(t["prompt"] and t["expect"])

    def test_installer_claude_target_and_init_project(self):
        with tempfile.TemporaryDirectory() as t:
            r = run("bash", os.path.join(ROOT, "tools", "install.sh"), "--project", t, "--target", "claude", "--skill", "af-orchestrator")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(os.path.isfile(os.path.join(t, ".claude", "skills", "af-orchestrator", "SKILL.md")))
            r = run("bash", os.path.join(ROOT, "tools", "init_project.sh"), t)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(os.path.isfile(os.path.join(t, "GEMINI.md")))
            self.assertTrue(os.path.isfile(os.path.join(t, ".agent", "skills", "af-honest-reporting", "SKILL.md")))
            open(os.path.join(t, "GEMINI.md"), "w").write("mine")
            run("bash", os.path.join(ROOT, "tools", "init_project.sh"), t)
            self.assertEqual(open(os.path.join(t, "GEMINI.md")).read(), "mine")


if __name__ == "__main__":
    unittest.main()
