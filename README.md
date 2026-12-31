# Software Engineering Skills for Claude Code, Codex and Cursor

**Make your AI coding agent work like a senior engineer.** Seventeen free agent skills for every software engineer, from your first job to staff and principal, by Asim Khan. They work in any programming language, with Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI and other AI coding agents that read `SKILL.md`.

[![Validate skills](https://github.com/asimk1308/senior-staff-engineer-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/asimk1308/senior-staff-engineer-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-6f42c1.svg)](https://agentskills.io/specification)

![Senior and Staff Engineer Skills: design, plan, build, review, ship and run](assets/social-preview.png)

Most coding agents write code well and judge it badly. They praise weak designs, pad reviews with style comments and call a risky migration safe. These skills teach it the habits of senior and staff engineers: show proof, name the risk, propose the smallest fix, and say "I don't know" when it doesn't.

Each skill works out your language, framework and database from the code, then checks for that stack's own traps: Python, TypeScript, Go, Java, C#, Ruby, Rust or anything else your agent can read. They also know what breaks services in every language, such as retries, locks, connection pools, risky migrations and tenants that can see each other's data.

## Quick start

Install the plugin if your agent supports it. That is what gives you the `asimkhan:` names, and it is easier to update.

**Claude Code:** skills show up as `/asimkhan:pr-review`, `/asimkhan:merge-check` and so on.

```text
/plugin marketplace add asimk1308/senior-staff-engineer-skills
/plugin install asimkhan@asimk1308-skills
```

**GitHub Copilot:** install the same plugin. VS Code shows the same names and finds plugins you install with the Copilot CLI.

```bash
copilot plugin marketplace add asimk1308/senior-staff-engineer-skills
copilot plugin install asimkhan@asimk1308-skills
```

**Codex:** install the same plugin.

```bash
codex plugin marketplace add asimk1308/senior-staff-engineer-skills
codex plugin add asimkhan@asimk1308-skills
```

**Cursor, Gemini CLI and other agents:** use the `skills` CLI. Skills show up with a hyphen, for example `asimkhan-pr-review`.

```bash
npx skills add asimk1308/senior-staff-engineer-skills
```

Then ask your agent in plain words:

```text
Review this branch against main
```

The right skill loads by itself. The [website](https://asimk1308.github.io/senior-staff-engineer-skills/) has a page for each one. See [Install](#install) for VS Code, single skills and manual setup.

## Skills

| Stage | Skill | What it does | Try saying |
|---|---|---|---|
| Understand | [flow-explainer](skills/flow-explainer/SKILL.md) | Documents how a whole system works, in one repo or many, for business and engineering readers, with both ends of every link checked | "How does this system work?" |
| Understand | [code-history](skills/code-history/SKILL.md) | Finds out why old code is there before you change it, and says when nobody wrote it down | "Can I delete this sleep?" |
| Design | [system-design](skills/system-design/SKILL.md) | Writes a 1 to 2 page system design, RFC or ADR with two real options | "Kafka or polling for this?" |
| Design | [design-review](skills/design-review/SKILL.md) | Finds what a design is missing, risks or overbuilds, and runs a pre-mortem | "What's wrong with this design?" |
| Plan | [migration-plan](skills/migration-plan/SKILL.md) | Plans a big migration in small steps you can undo | "How do we get off this database?" |
| Plan | [story-splitter](skills/story-splitter/SKILL.md) | Splits a Jira story or ticket into the few mergeable sub-tasks it needs | "Break down this ticket" |
| Whole ticket | [ticket-to-pr](skills/ticket-to-pr/SKILL.md) | Takes a ticket from open questions to a reviewed, merge-ready change, using the other skills in order | "Take this ticket end to end" |
| Across teams | [staff-engineer](skills/staff-engineer/SKILL.md) | Runs work that crosses services or teams, using the other skills in order | "Lead this change, several teams depend on it" |
| Build | [simplify-code](skills/simplify-code/SKILL.md) | Removes duplication and needless complexity, same behaviour | "Clean up what we just wrote" |
| Review | [pr-explainer](skills/pr-explainer/SKILL.md) | Explains a PR or feature end to end, once in plain words and once for reviewers | "Explain this PR to me and my product manager" |
| Review | [pr-review](skills/pr-review/SKILL.md) | Reviews a pull request for real bugs, with file, line, proof and fix. Say "coach" for comments that teach | "Review this PR" |
| Ship | [blast-radius](skills/blast-radius/SKILL.md) | Finds every consumer a change affects, across services, and gives a safe order | "What will this rename break?" |
| Ship | [merge-check](skills/merge-check/SKILL.md) | Go or no-go on migrations, rollback, config and security exposure | "Is this safe to deploy?" |
| Ship | [production-readiness](skills/production-readiness/SKILL.md) | Go or no-go for a whole service before launch or a traffic jump | "Are we ready to launch?" |
| Run | [debug-root-cause](skills/debug-root-cause/SKILL.md) | Reproduces a bug, proves the cause, then fixes it | "Why does this fail only in prod?" |
| Run | [performance-tuning](skills/performance-tuning/SKILL.md) | Finds the bottleneck and proves the smallest fix | "Why is this endpoint slow?" |
| Learn | [incident-postmortem](skills/incident-postmortem/SKILL.md) | Turns incident notes into a short blameless postmortem | "Write the postmortem for this outage" |

## Example

This is the report format `pr-review` uses. The finding below is made up to show the shape.

```text
REQUEST CHANGES | 🔴 1 🟠 0 🟢 0 | a1b2c3d
A retry after a timeout sends the invoice twice.

1. 🔴 Save the idempotency key before calling the gateway
   src/invoices/send.ts:88  gateway.send(invoice, randomUUID())
   Why:  the key is new on every attempt, so the gateway can't spot the retry
   Fix:  create the key once, store it with the invoice, reuse it on retry
   Test: time out the first call, retry, expect one invoice at the gateway
```

To see a full `flow-explainer` document, read the [Spring PetClinic example](examples/flow-explainer-petclinic.md).

## Install

### Claude Code plugin

```text
/plugin marketplace add asimk1308/senior-staff-engineer-skills
/plugin install asimkhan@asimk1308-skills
```

Restart Claude Code, then type `/asimkhan` to see all seventeen.

### GitHub Copilot plugin

Copilot CLI:

```bash
copilot plugin marketplace add asimk1308/senior-staff-engineer-skills
copilot plugin install asimkhan@asimk1308-skills
```

VS Code without the CLI: run **Chat: Install Plugin From Source** from the Command Palette and enter `https://github.com/asimk1308/senior-staff-engineer-skills`.

### Codex plugin

```bash
codex plugin marketplace add asimk1308/senior-staff-engineer-skills
codex plugin add asimkhan@asimk1308-skills
```

### Cursor, Gemini CLI and other agents

The [`skills` CLI](https://github.com/vercel-labs/skills) finds your agent and copies the files.

```bash
npx skills add asimk1308/senior-staff-engineer-skills --list                        # see what's inside
npx skills add asimk1308/senior-staff-engineer-skills --skill asimkhan-pr-review    # install one
```

### Manual

```bash
git clone https://github.com/asimk1308/senior-staff-engineer-skills.git
mkdir -p ~/.claude/skills
cp -r senior-staff-engineer-skills/npx/asimkhan-pr-review ~/.claude/skills/
```

For other agents, copy the folder into the skills directory your agent reads.

### Claude app

Zip one skill folder from `npx/` and upload it as a custom skill in the app's settings.

### Skill names

| Installed with | Name you see |
|---|---|
| Plugin | `asimkhan:pr-review` |
| `npx skills` or a manual copy | `asimkhan-pr-review` |

A plugin adds its own name and a colon in front of each skill. `npx skills` only copies files, and the [skill format](https://agentskills.io/specification) doesn't allow a colon in a name, so those copies use a hyphen. Some Copilot and Codex screens list plugin skills by their short name, `pr-review`.

Pick one way to install, or every skill shows up twice.

### Switch from npx to the plugin

1. Run `npx skills remove` and pick the old copies. Add `-g` if you installed them globally.
2. If you have the old `asim-khan` plugin, run `/plugin uninstall asim-khan@asimk1308-skills`, then `/plugin marketplace update asimk1308-skills`.
3. Install the plugin as shown above and restart your agent.

## How the skills work together

```mermaid
flowchart LR
  N[flow-explainer] --> A[system-design] --> B[design-review]
  B --> C[migration-plan]
  B --> D[story-splitter]
  C --> D
  D --> E[Write code]
  P[code-history] --> E
  E --> F[simplify-code]
  F --> G[pr-review]
  F --> M[pr-explainer]
  M --> G
  G --> O[blast-radius]
  G --> H[merge-check]
  O --> H
  H --> I[Running in production]
  Q[production-readiness] --> I
  I --> J[debug-root-cause]
  I --> K[performance-tuning]
  J --> L[incident-postmortem]
```

Two skills run the others for you:

- **`ticket-to-pr`, the senior engineer's path:** one ticket, one team.
- **`staff-engineer`, the staff engineer's path:** work that needs several services or teams to move together.

`ticket-to-pr` asks the product manager's questions first, picks a flow by the size of the work, and stops for your approval on a big design.

Each one also works alone. They hand over to each other, so `pr-review` leaves release safety to `merge-check` instead of half doing it.

## Principles

- **Proof or silence.** A finding needs a quoted line, a failing case or a measurement.
- **Nothing invented.** Numbers are marked measured, given or assumed.
- **Read-only by default.** Review skills never comment on, approve or merge anything.
- **Small answers.** "One task is enough" and "nothing worth changing" are valid results.
- **Few tokens.** Skills are short, have no scripts to run, and load extra detail only when needed.

## Who are they for?

- **New to the job?** Get the review a good senior would give you, with the reason behind each point.
- **Building features every day?** Split tickets, find bugs and clean up code before anyone else sees it.
- **Senior, staff or principal?** Challenge designs, plan migrations and decide if a release is safe.
- **Working alone?** Get a second opinion when there is nobody to ask.

## FAQ

**What are the best Claude Code skills for senior engineers?** The ones that help with judgment, since the agent already writes code well. Start with `pr-review` and `system-design`, then add `merge-check` before you deploy.

**Do I need to be a senior engineer?** No. The skills bring the senior judgment, and they explain it in plain words. Start with `pr-review` on your own branch before you ask a teammate.

**What makes these staff engineer skills?** They cover work that goes beyond one pull request: choosing a design, planning a migration, deciding if a release is safe, and learning from an outage.

**Is there a Claude skill for system design?** Yes, `system-design`. It asks about scale and constraints, compares two options that would both work, and writes a short design doc. Use `design-review` to challenge one you already have.

**Is there a skill that explains a codebase?** Yes, `flow-explainer`. It explains how an existing system works through its major flows: what the business gets, which code runs, where data goes and what happens on failure. Use it when you're new to a codebase or inherit a system.

**Is there a skill that explains a pull request?** Yes, `pr-explainer`. It follows the change through the real code, across services, and explains it twice: in plain words, and in detail for reviewers. It also lists what the description claims but the code doesn't do.

**Is there a skill that does a whole ticket?** Yes, `ticket-to-pr`. It asks the open questions first, in words a product manager can answer, then designs, splits, builds, simplifies and reviews as the size needs. It never commits, pushes or opens a pull request unless you ask.

**Is there a skill that finds breaking changes?** Yes, `blast-radius`. It finds what reads the field, endpoint, event or column you are changing, says what fails and what goes silently wrong, and lists the places it couldn't search.

**Is there a skill for staff engineers?** Yes, `staff-engineer`. It finds who a change affects and who must agree, picks the right skills, writes a one page brief and stops for your approval before any code.

**Can I use them for code review only?** Yes. The plugin installs all seventeen, and you only use the ones you need. To install one skill, run `npx skills add asimk1308/senior-staff-engineer-skills --skill asimkhan-pr-review`.

**Which languages does it support?** Any language your agent can read. The skills hold no list of supported languages. They describe what goes wrong, such as lost errors, races and leaked connections, and the agent checks how that happens in your stack and version.

**Can I add my team's rules?** Yes. Put them in your repo's `AGENTS.md`, `CLAUDE.md` or `CONTRIBUTING.md`. `pr-review` reads those first and they win over the skill.

**What is an agent skill?** A folder with a `SKILL.md` file that teaches an AI agent one job. The agent loads it only when a request matches. The format is an [open standard](https://agentskills.io).

## Tests

Every skill has at least one test in [`evals/`](evals/README.md). A script gives Claude the same task with and without the skills and counts what it gets right, plus the mistakes it makes. No results are published yet.

## Research

The advice in these skills was checked against published studies, including work from MIT, Oxford, Cambridge, Toronto, Zurich and Google. [RESEARCH.md](RESEARCH.md) lists each finding, its limits and what it changed.

## Contributing

Bug reports and new skills are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. If a skill gave you a bad result, open an issue with the prompt and what you expected.

## Author

Built by [Asim Khan](https://github.com/asimk1308).

## License

[MIT](LICENSE). Some skills adapt other MIT-licensed work, credited in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
