#!/usr/bin/env python3
"""Build npx/: copies of every skill with an asimkhan- prefix, for agents that don't add the plugin name.

Plugins read skills/ and add the prefix themselves. `npx skills` skips skills/ (marked internal) and reads npx/.
Run after changing a skill. Use --check to only compare.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREFIX = "asimkhan-"
SRC, OUT = ROOT / "skills", ROOT / "npx"


def build():
    names = sorted(p.name for p in SRC.iterdir() if p.is_dir())
    refs = re.compile(r"(?<![\w/-])(" + "|".join(names) + r")(?![\w/-])")
    files = {}
    for name in names:
        for path in sorted(p for p in (SRC / name).rglob("*") if p.is_file()):
            text = path.read_text(encoding="utf-8")
            if path.name == "SKILL.md":
                if "\n  internal: true\n" not in text:
                    sys.exit(f"{name}: add 'internal: true' under metadata, or npx installs it twice")
                text = text.replace("\n  internal: true\n", "\n", 1)
            files[f"{PREFIX}{name}/{path.relative_to(SRC / name).as_posix()}"] = refs.sub(PREFIX + r"\1", text)
    return files


def main():
    files = build()
    existing = {p.relative_to(OUT).as_posix(): p for p in OUT.rglob("*") if p.is_file()} if OUT.exists() else {}
    if "--check" in sys.argv:
        stale = [f for f in files if f not in existing or existing[f].read_text(encoding="utf-8") != files[f]]
        stale += [f for f in existing if f not in files]
        if stale:
            sys.exit("npx/ is out of date, run scripts/build_npx.py: " + ", ".join(sorted(stale)))
        print("npx/ is up to date")
        return
    for name, path in existing.items():
        if name not in files:
            path.unlink()
    for name, text in files.items():
        (OUT / name).parent.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"built {len(files)} files")


if __name__ == "__main__":
    main()
