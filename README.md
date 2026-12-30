# Backend Agent Skills

**Agent skills for backend engineers, from first design to safe deploy.** They work with Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI and other AI coding agents that read `SKILL.md`, and with **any programming language**.

[![Validate skills](https://github.com/asimk1308/backend-agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/asimk1308/backend-agent-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-6f42c1.svg)](https://agentskills.io/specification)

![Backend Agent Skills: split, design, review, simplify, merge and tune](assets/social-preview.png)

Most coding agents write code well and judge it badly. They praise weak designs, pad reviews with style comments and call a risky migration safe. These skills make the agent work like a senior backend engineer: show proof, name the risk, propose the smallest fix, and say "I don't know" when it doesn't.

Each skill works out your language, framework and database from the code, then checks for that stack's own traps: Python, TypeScript, Go, Java, C#, Ruby, Rust or anything else your agent can read. They also know what breaks services in every language, such as retries, locks, connection pools, risky migrations and tenants that can see each other's data.

## Quick start

```bash
npx skills add asimk1308/backend-agent-skills
```

Then ask your agent in plain words:

```text
Review this branch against main
```

The right skill loads by itself. See [Install](#install) for Claude Code plugins and manual setup.

## Skills

| Stage | Skill | What it does | Try saying |
|---|---|---|---|
| Plan | [story-splitter](skills/story-splitter/SKILL.md) | Splits a Jira story or ticket into the few mergeable sub-tasks it needs | "Break down this ticket" |
| Design | [design-doc](skills/design-doc/SKILL.md) | Writes a 1 to 2 page design doc, RFC or ADR with two real options | "Kafka or polling for this?" |
| Design | [design-review](skills/design-review/SKILL.md) | Finds what a design is missing, risks or overbuilds | "What's wrong with this design?" |
| Build | [simplify-code](skills/simplify-code/SKILL.md) | Removes duplication and needless complexity, same behaviour | "Clean up what we just wrote" |
| Review | [pr-review](skills/pr-review/SKILL.md) | Reviews a pull request for real bugs, with file, line, proof and fix | "Review this PR" |
| Ship | [merge-check](skills/merge-check/SKILL.md) | Go or no-go on migrations, rollback, config and security exposure | "Is this safe to deploy?" |
| Run | [performance-tuning](skills/performance-tuning/SKILL.md) | Finds the bottleneck and proves the smallest fix | "Why is this endpoint slow?" |
| Share | [linkedin-posts](skills/linkedin-posts/SKILL.md) | Turns engineering work into a LinkedIn post in your own voice | "Give me something to post" |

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

## Install

### Any agent

The [`skills` CLI](https://github.com/vercel-labs/skills) finds your agent and copies the files.

```bash
npx skills add asimk1308/backend-agent-skills --list               # see what's inside
npx skills add asimk1308/backend-agent-skills --skill pr-review    # install one
```

### Claude Code plugin

```text
/plugin marketplace add asimk1308/backend-agent-skills
/plugin install backend-agent-skills@asimk1308-skills
```

Plugin skills carry a prefix, for example `/backend-agent-skills:pr-review`.

### Manual

```bash
git clone https://github.com/asimk1308/backend-agent-skills.git
mkdir -p ~/.claude/skills
cp -r backend-agent-skills/skills/pr-review ~/.claude/skills/
```

For other agents, copy the folder into the skills directory your agent reads.

### Claude app

Zip one skill folder and upload it as a custom skill in the app's settings.

## How the skills work together

```mermaid
flowchart LR
  A[design-doc] --> B[design-review]
  B --> C[story-splitter]
  C --> D[Write code]
  D --> E[simplify-code]
  E --> F[pr-review]
  F --> G[merge-check]
  G --> H[performance-tuning]
```

Each one also works alone. They hand over to each other, so `pr-review` leaves release safety to `merge-check` instead of half doing it.

## Principles

- **Proof or silence.** A finding needs a quoted line, a failing case or a measurement.
- **Nothing invented.** Numbers are marked measured, given or assumed.
- **Read-only by default.** Review skills never comment on, approve or merge anything.
- **Small answers.** "One task is enough" and "nothing worth changing" are valid results.
- **Few tokens.** Each skill is one short file with no scripts to run.

## FAQ

**Which languages does it support?** Any language your agent can read. The skills hold no list of supported languages. They describe what goes wrong, such as lost errors, races and leaked connections, and the agent checks how that happens in your stack and version.

**Can I add my team's rules?** Yes. Put them in your repo's `AGENTS.md`, `CLAUDE.md` or `CONTRIBUTING.md`. `pr-review` reads those first and they win over the skill.

**What is an agent skill?** A folder with a `SKILL.md` file that teaches an AI agent one job. The agent loads it only when a request matches. The format is an [open standard](https://agentskills.io).

## Contributing

Bug reports and new skills are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. If a skill gave you a bad result, open an issue with the prompt and what you expected.

## License

[MIT](LICENSE). Some skills adapt other MIT-licensed work, credited in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
