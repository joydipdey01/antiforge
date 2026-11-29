#!/usr/bin/env python3
"""Scaffold a new ANTIFORGE skill that passes validation once the sections are filled in.
Copyright (c) 2026 Joydip Dey. All Rights Reserved.
Usage: python tools/new_skill.py af-my-skill "Title" "Category" "Description (60-500 chars)"
"""
import os, re, sys

def main():
    if len(sys.argv) != 5:
        print(__doc__); return 2
    name, title, cat, desc = sys.argv[1:]
    if not re.match(r"^af-[a-z0-9]+(?:-[a-z0-9]+)*$", name):
        print("error: name must be kebab-case and start with 'af-'", file=sys.stderr); return 2
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    d = os.path.join(root, "skills", name)
    if os.path.exists(d):
        print(f"error: {name} already exists", file=sys.stderr); return 2
    os.makedirs(d)
    tpl = open(os.path.join(root, "templates", "SKILL.template.md"), encoding="utf-8").read()
    ver = open(os.path.join(root, "VERSION")).read().strip()
    out = (tpl.replace("{{name}}", name).replace("{{title}}", title).replace("{{category}}", cat)
              .replace("{{description}}", desc.replace('"', '\\"')).replace("{{version}}", ver))
    open(os.path.join(d, "SKILL.md"), "w", encoding="utf-8").write(out)
    print(f"created skills/{name}/SKILL.md. Fill in every section, then run: python tools/build_index.py && python tools/validate.py")
    return 0

if __name__ == "__main__":
    sys.exit(main())
