# Working in this repo

This repo holds agent skills, one per folder in `skills/`. There is no build.

- Follow `CONTRIBUTING.md` when you change or add a skill.
- Run `python3 scripts/validate.py` before you finish.
- Never add employer names, internal class names, ticket IDs or other private details.
- Bump `version` in the plugin files for Claude, Codex, Cursor and `.agents/plugins/marketplace.json` and add a `CHANGELOG.md` entry when a skill changes.
- `npx/` is generated from `skills/`. Never edit it. Run `python3 scripts/build_npx.py` after changing a skill.
- The website in `docs/` is generated. Edit `scripts/site.json`, then run `python3 scripts/build_site.py`.
- After a release, run `sh scripts/publish_directory_branch.sh` to update the `directory` branch, which the Claude directory listing uses.
