#!/usr/bin/env python3
"""ANTIFORGE validator. Checks every skill against the Antigravity SKILL.md format and ANTIFORGE rules.
Copyright (c) 2026 Joydip Dey. All Rights Reserved.

Checks: frontmatter present with name + description, name matches folder and is kebab-case,
description length, required sections, referenced bundled files exist, copyright credit present,
registry (skills.json) in sync, no placeholder text.
Usage: python tools/validate.py [repo-root]    Exit code 0 = pass, 1 = failures.
No third-party dependencies.
"""
import json, os, re, sys

REQUIRED_SECTIONS = ["## Goal", "## Use this skill when", "## Do not use this skill when", "## Workflow", "## Quality gates"]
NAME_RX = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PLACEHOLDERS = re.compile(r"\b(TODO|FIXME|TBD|FILL IN|YOUR TEXT HERE)\b", re.I)
CREDIT = "Joydip Dey"

def parse_frontmatter(text):
    if not text.startswith("---\n"): return None, text
    end = text.find("\n---\n", 4)
    if end == -1: return None, text
    block, body = text[4:end], text[end + 5:]
    data = {}
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'": v = v[1:-1]
            data[m.group(1)] = v
    return data, body

def validate_skill(path, name):
    errs = []
    f = os.path.join(path, "SKILL.md")
    if not os.path.isfile(f): return [f"{name}: missing SKILL.md"]
    text = open(f, encoding="utf-8").read()
    fm, body = parse_frontmatter(text)
    if fm is None: return [f"{name}: missing or malformed YAML frontmatter"]
    if fm.get("name") != name: errs.append(f"{name}: frontmatter name '{fm.get('name')}' does not match folder")
    if not NAME_RX.match(name): errs.append(f"{name}: name must be lowercase kebab-case")
    d = fm.get("description", "")
    if not d: errs.append(f"{name}: missing description")
    elif not 60 <= len(d) <= 500: errs.append(f"{name}: description length {len(d)} outside 60-500")
    for s in REQUIRED_SECTIONS:
        if s not in body: errs.append(f"{name}: missing section '{s}'")
    if CREDIT not in text: errs.append(f"{name}: missing credit to {CREDIT}")
    if PLACEHOLDERS.search(body): errs.append(f"{name}: contains placeholder text")
    for rel in re.findall(r"`((?:references|scripts|assets)/[^`\s]+)`", body):
        if not os.path.exists(os.path.join(path, rel)): errs.append(f"{name}: referenced file missing: {rel}")
    sd = os.path.join(path, "scripts")
    if os.path.isdir(sd):
        for fn in sorted(os.listdir(sd)):
            fp = os.path.join(sd, fn)
            if fn.endswith(".py"):
                with open(fp, encoding="utf-8") as fh: src = fh.read()
                try: compile(src, fp, "exec")
                except SyntaxError as e: errs.append(f"{name}: script has a syntax error: {fn}: line {e.lineno}")
                if CREDIT not in src: errs.append(f"{name}: script missing credit: {fn}")
    return errs

def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
    sdir = os.path.join(root, "skills")
    if not os.path.isdir(sdir):
        print("error: skills/ directory not found", file=sys.stderr); return 1
    names = sorted(n for n in os.listdir(sdir) if os.path.isdir(os.path.join(sdir, n)))
    errs = []
    for n in names: errs += validate_skill(os.path.join(sdir, n), n)
    reg_path = os.path.join(root, "skills.json")
    if os.path.isfile(reg_path):
        reg = json.load(open(reg_path, encoding="utf-8"))
        reg_names = sorted(s["name"] for s in reg["skills"])
        if reg_names != names: errs.append(f"skills.json out of sync: missing {sorted(set(names)-set(reg_names))}, extra {sorted(set(reg_names)-set(names))}")
    else:
        errs.append("skills.json missing (run tools/build_index.py)")
    for e in errs: print("FAIL", e)
    print(f"{len(names)} skill(s) checked, {len(errs)} problem(s)")
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main())
