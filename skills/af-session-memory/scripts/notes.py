#!/usr/bin/env python3
"""ANTIFORGE session notes: tiny file-based memory in .antiforge/ (notes.md and failures.md).
Copyright (c) 2026 Joydip Dey. All Rights Reserved.
Usage:
  notes.py show
  notes.py add <command|convention|decision|constraint> "fact"
  notes.py fail "what was tried" "what happened" "what to do instead"
  notes.py check <keyword>
Set ANTIFORGE_NOTES_DIR to override the directory (default: ./.antiforge). Never store secrets here.
"""
import datetime, os, sys

CATS = ("command", "convention", "decision", "constraint")
SECRETISH = ("password", "passwd", "secret", "api_key", "apikey", "token", "BEGIN PRIVATE KEY")

def d():
    p = os.environ.get("ANTIFORGE_NOTES_DIR", ".antiforge")
    os.makedirs(p, exist_ok=True)
    return p

def append(name, line):
    path = os.path.join(d(), name)
    new = not os.path.exists(path)
    with open(path, "a", encoding="utf-8") as f:
        if new: f.write(f"# {'Project notes' if name == 'notes.md' else 'Failed approaches'}\n\nANTIFORGE session memory. Keep facts short; never store secrets.\n\n")
        f.write(line + "\n")

def today(): return datetime.date.today().isoformat()

def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 0
    cmd = a[0]
    if cmd in ("add", "fail") and any(s.lower() in " ".join(a[1:]).lower() for s in SECRETISH):
        print("refused: text looks like it contains a secret; do not store secrets in notes", file=sys.stderr); return 2
    if cmd == "add" and len(a) == 3 and a[1] in CATS:
        append("notes.md", f"- [{a[1]}] {a[2]} ({today()})"); print("noted"); return 0
    if cmd == "fail" and len(a) == 4:
        append("failures.md", f"- {today()} | tried: {a[1]} | result: {a[2]} | instead: {a[3]}"); print("failure logged"); return 0
    if cmd == "check" and len(a) == 2:
        hits = []
        for n in ("failures.md", "notes.md"):
            p = os.path.join(d(), n)
            if os.path.exists(p):
                hits += [f"{n}: {l.strip()}" for l in open(p, encoding="utf-8") if a[1].lower() in l.lower()]
        print("\n".join(hits) if hits else "no matching notes"); return 0
    if cmd == "show":
        shown = False
        for n in ("notes.md", "failures.md"):
            p = os.path.join(d(), n)
            if os.path.exists(p): print(open(p, encoding="utf-8").read()); shown = True
        if not shown: print("no notes yet")
        return 0
    print(__doc__, file=sys.stderr); return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
