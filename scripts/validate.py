#!/usr/bin/env python3
"""Check every skill against the Agent Skills spec and the README. Needs PyYAML."""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check_skill(folder, readme):
    path = folder / "SKILL.md"
    if not path.is_file():
        errors.append(f"{folder.name}: SKILL.md is missing")
        return
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        errors.append(f"{folder.name}: frontmatter is missing")
        return
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        errors.append(f"{folder.name}: invalid YAML: {exc}")
        return
    if not isinstance(meta, dict):
        errors.append(f"{folder.name}: frontmatter must be a mapping")
        return
    name = str(meta.get("name") or "")
    description = str(meta.get("description") or "")
    if name != folder.name:
        errors.append(f"{folder.name}: name is '{name}', must match the folder")
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append(f"{folder.name}: invalid name")
    if not 1 <= len(description) <= 1024:
        errors.append(f"{folder.name}: description is {len(description)} characters, allowed 1 to 1024")
    if not match.group(2).strip():
        errors.append(f"{folder.name}: body is empty")
    if len(text.splitlines()) > 500:
        errors.append(f"{folder.name}: over 500 lines")
    for target in re.findall(r"\]\((?!https?://|#)([^)#]+)\)", match.group(2)):
        if not (folder / target).is_file():
            errors.append(f"{folder.name}: broken link {target}")
    if folder.name not in tested:
        errors.append(f"{folder.name}: no case in evals/cases")
    if f"skills/{folder.name}/SKILL.md" not in readme:
        errors.append(f"{folder.name}: not linked in README.md")


tested = {json.loads(p.read_text(encoding="utf-8"))["skill"] for p in (ROOT / "evals" / "cases").glob("*/case.json")}
readme = (ROOT / "README.md").read_text(encoding="utf-8")
folders = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
if not folders:
    errors.append("no skills found")
for folder in folders:
    check_skill(folder, readme)
for target in re.findall(r"\]\((?!https?://|#)([^)#]+)\)", readme):
    if not (ROOT / target).exists():
        errors.append(f"README.md: broken link {target}")
versions = set()
for manifest in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".codex-plugin/plugin.json",
                 ".cursor-plugin/plugin.json", ".agents/plugins/marketplace.json"):
    try:
        data = json.loads((ROOT / manifest).read_text(encoding="utf-8"))
        versions.update(item["version"] for item in [data, *data.get("plugins", [])] if "version" in item)
    except (OSError, ValueError) as exc:
        errors.append(f"{manifest}: {exc}")
if len(versions) != 1:
    errors.append(f"plugin files disagree on the version: {sorted(versions)}")

for error in errors:
    print(f"ERROR {error}")
print(f"{len(folders)} skills checked, {len(errors)} errors")
sys.exit(bool(errors))
