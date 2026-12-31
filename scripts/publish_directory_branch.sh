#!/bin/sh
# Rebuild the "directory" branch: only the plugin files that the Claude directory accepts.
# Run from a clean main after each release: sh scripts/publish_directory_branch.sh
set -eu
root=$(git rev-parse --show-toplevel)
cd "$root"
[ -z "$(git status --porcelain)" ] || { echo "Commit or stash your changes first." >&2; exit 1; }
version=$(python3 -c 'import json; print(json.load(open(".claude-plugin/plugin.json"))["version"])')
work=$(mktemp -d)
trap 'cd "$root"; git worktree remove --force "$work/tree" 2>/dev/null || true; rm -rf "$work"' EXIT
git fetch -q origin '+refs/heads/directory:refs/remotes/origin/directory' 2>/dev/null || true
if git rev-parse -q --verify origin/directory >/dev/null; then
  git worktree add -q --detach "$work/tree" origin/directory
else
  git worktree add -q --detach "$work/tree" main
  git -C "$work/tree" checkout -q --orphan "directory-build-$$"
fi
cd "$work/tree"
git rm -rfq --ignore-unmatch . >/dev/null
mkdir -p .claude-plugin
cp "$root/.claude-plugin/plugin.json" .claude-plugin/plugin.json
cp "$root/assets/icon.png" .claude-plugin/icon.png
cp -R "$root/skills" skills
cp "$root/LICENSE" "$root/THIRD_PARTY_NOTICES.md" .
cat > README.md <<'TEXT'
# Senior & Staff Engineer Skills

Seventeen skills that make your AI coding agent work like a senior engineer: code review, PR and codebase explanations, debugging, system design, design review, refactoring, code history, breaking change checks, production readiness, safe deploys, performance, ticket splitting, whole tickets end to end, work across teams, migration plans and postmortems. They work in any programming language.

## Try these

- "Review this branch against main" uses `pr-review` and gives proven bugs with a fix.
- "Why does this test fail only sometimes?" uses `debug-root-cause` and finds the cause before changing code.
- "Is this migration safe to deploy?" uses `merge-check` and gives a go or no-go.
- "Kafka or polling for order updates?" uses `system-design` and compares two real options.

The right skill loads by itself. You can also run one by name, such as `/asimkhan:pr-review`.

## If something goes wrong

- **The skill didn't load:** run it by name.
- **The answer was wrong or missed something:** [open an issue](https://github.com/asimk1308/senior-staff-engineer-skills/issues) with the prompt and what you expected. Remove private code first.
- **You found a security problem:** follow the [security page](https://github.com/asimk1308/senior-staff-engineer-skills/blob/main/SECURITY.md).

## What it does with your data

The skills contain instructions only. They run no scripts, need no account and collect no data.

This branch holds only the plugin files. The full project, tests and research are on the [main branch](https://github.com/asimk1308/senior-staff-engineer-skills).
TEXT
git add -A
if git diff --cached --quiet; then echo "The directory branch is already up to date."; exit 0; fi
git commit -qm "Release $version"
git push origin HEAD:refs/heads/directory
echo "Published $version to the directory branch."
