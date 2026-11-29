#!/usr/bin/env python3
"""ANTIFORGE verify: detect the project stack, run its checks, and print an evidence table and verdict.
Copyright (c) 2026 Joydip Dey. All Rights Reserved.

Usage: python verify.py [project-dir] [--dry-run] [--json] [--timeout SECONDS]

Detects Node (npm, pnpm, yarn scripts), Python (ruff, mypy, pytest or unittest), Go, and Rust.
Only runs tools that are present; anything it cannot run is reported as SKIPPED, never as passed.

Final line:  ANTIFORGE-VERDICT: PASS | FAIL | INCOMPLETE
  PASS        at least one test step passed and no step failed
  FAIL        any step failed or timed out
  INCOMPLETE  nothing failed, but no tests ran, so success is unproven
Exit codes: 0 PASS, 1 FAIL, 3 INCOMPLETE, 2 usage error.
"""
import importlib.util, json, os, shutil, subprocess, sys, time

def has(p, *names): return any(os.path.exists(os.path.join(p, n)) for n in names)

def node_steps(p):
    steps = []
    try:
        pkg = json.load(open(os.path.join(p, "package.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return [("node", "package", None, "package.json unreadable")]
    sc = pkg.get("scripts", {})
    pm = "pnpm" if has(p, "pnpm-lock.yaml") else "yarn" if has(p, "yarn.lock") else "npm"
    if not shutil.which(pm): return [("node", "package manager", None, f"{pm} not found")]
    if not os.path.isdir(os.path.join(p, "node_modules")):
        return [("node", "dependencies", None, "node_modules missing: install dependencies first")]
    def run(s): return [pm, "run", s] if pm != "yarn" else ["yarn", s]
    for kind, names in (("types", ("typecheck", "type-check", "tsc")), ("lint", ("lint",)), ("test", ("test",)), ("build", ("build",))):
        s = next((n for n in names if n in sc), None)
        if kind == "test" and s and "no test specified" in sc[s]: s = None
        if s: steps.append((kind, f"{pm} run {s}", run(s) if not (kind == "test" and pm == "npm") else ["npm", "test"], None))
        else: steps.append((kind, f"{kind} script", None, f"no '{names[0]}' script in package.json"))
    return steps

def python_steps(p):
    steps = []
    py = sys.executable
    def mod(m): return importlib.util.find_spec(m) is not None
    if mod("ruff"): steps.append(("lint", "ruff check .", [py, "-m", "ruff", "check", "."], None))
    else: steps.append(("lint", "ruff", None, "ruff not installed"))
    cfg = has(p, "mypy.ini", ".mypy.ini") or ("[tool.mypy]" in open(os.path.join(p, "pyproject.toml"), encoding="utf-8").read() if has(p, "pyproject.toml") else False)
    if cfg and mod("mypy"): steps.append(("types", "mypy .", [py, "-m", "mypy", "."], None))
    else: steps.append(("types", "mypy", None, "no mypy config or mypy not installed"))
    test_files = []
    for d, dirs, files in os.walk(p):
        dirs[:] = [x for x in dirs if x not in {".git", "node_modules", ".venv", "venv", "__pycache__"}]
        test_files += [f for f in files if (f.startswith("test_") or f.endswith("_test.py")) and f.endswith(".py")]
    if not test_files: steps.append(("test", "tests", None, "no Python test files found"))
    elif mod("pytest"): steps.append(("test", "pytest -q", [py, "-m", "pytest", "-q"], None))
    else:
        d = "tests" if os.path.isdir(os.path.join(p, "tests")) else "."
        steps.append(("test", f"unittest discover -s {d}", [py, "-m", "unittest", "discover", "-s", d], None))
    return steps

def tool_steps(p, tool, checks):
    if not shutil.which(tool): return [(k, n, None, f"{tool} not found") for k, n, _ in checks]
    return [(k, n, c, None) for k, n, c in checks]

def detect(p):
    steps = []
    if has(p, "package.json"): steps += node_steps(p)
    if has(p, "pyproject.toml", "requirements.txt", "setup.py", "setup.cfg", "Pipfile") or any(f.endswith(".py") for f in os.listdir(p)) or os.path.isdir(os.path.join(p, "tests")):
        steps += python_steps(p)
    if has(p, "go.mod"): steps += tool_steps(p, "go", [("types", "go vet ./...", ["go", "vet", "./..."]), ("test", "go test ./...", ["go", "test", "./..."])])
    if has(p, "Cargo.toml"): steps += tool_steps(p, "cargo", [("types", "cargo check", ["cargo", "check"]), ("test", "cargo test", ["cargo", "test"])])
    return steps

def run_step(cmd, cwd, timeout):
    t = time.time()
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        out = (r.stdout + "\n" + r.stderr).strip()
        return ("pass" if r.returncode == 0 else "fail"), out, time.time() - t
    except subprocess.TimeoutExpired:
        return "fail", f"timed out after {timeout}s", time.time() - t
    except OSError as e:
        return "fail", str(e), time.time() - t

def key_line(out):
    lines = [l.strip() for l in out.splitlines() if l.strip()]
    return lines[-1][:90] if lines else ""

def main(argv):
    if any(a in ("-h", "--help") for a in argv): print(__doc__); return 0
    dry, as_json, timeout, path = False, False, 600, "."
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--dry-run": dry = True
        elif a == "--json": as_json = True
        elif a == "--timeout" and i + 1 < len(argv) and argv[i + 1].isdigit(): timeout = int(argv[i + 1]); i += 1
        elif a.startswith("-"): print(f"unknown option: {a}", file=sys.stderr); return 2
        else: path = a
        i += 1
    if not os.path.isdir(path): print(f"not a directory: {path}", file=sys.stderr); return 2
    path = os.path.abspath(path)
    steps = detect(path)
    rows = []
    for kind, name, cmd, why in steps:
        if cmd is None: rows.append(dict(kind=kind, check=name, status="skipped", detail=why, seconds=0.0)); continue
        if dry: rows.append(dict(kind=kind, check=name, status="planned", detail=" ".join(cmd), seconds=0.0)); continue
        st, out, secs = run_step(cmd, path, timeout)
        rows.append(dict(kind=kind, check=name, status=st, detail=key_line(out), seconds=round(secs, 1), output=out if st == "fail" else ""))
    failed = [r for r in rows if r["status"] == "fail"]
    test_pass = any(r["kind"] == "test" and r["status"] == "pass" for r in rows)
    verdict = "FAIL" if failed else "PASS" if test_pass else "INCOMPLETE"
    if dry: verdict = "PLANNED"
    if as_json:
        print(json.dumps({"path": path, "verdict": verdict, "steps": rows}, indent=2))
    else:
        print(f"ANTIFORGE verify: {path}\n")
        print(f"{'STATUS':<9}{'CHECK':<34}{'SECONDS':<9}KEY RESULT")
        for r in rows: print(f"{r['status'].upper():<9}{r['check']:<34}{r['seconds']:<9}{r['detail']}")
        for r in failed: print(f"\n--- output of failed step: {r['check']} (last 25 lines) ---\n" + "\n".join(r["output"].splitlines()[-25:]))
        if not rows: print("No supported project files detected (Node, Python, Go, Rust).")
        print(f"\nANTIFORGE-VERDICT: {verdict}")
    return {"PASS": 0, "FAIL": 1, "INCOMPLETE": 3, "PLANNED": 0}[verdict]

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
