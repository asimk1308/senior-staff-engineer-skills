# Contributing

## Report a bad result
Open an issue with the skill name, your agent, the prompt, what you got and what you expected. Remove company code and secrets first.

## Change or add a skill
1. Each skill is `skills/<name>/SKILL.md`. The folder name and the `name` field must match.
2. The `description` says what it does, when to use it and when not to. Keep it under 1024 characters.
3. Keep the file under 500 lines, in plain English, with rules an agent can act on.
4. Keep it independent of any language or framework. Describe the problem, not one stack's name for it.
5. Add the skill to the table in `README.md`.
6. Add a test case in `evals/cases/`. Don't reuse its example inside the skill.
7. Credit adapted work in `THIRD_PARTY_NOTICES.md`.
8. Run `python3 scripts/build_npx.py`, then `python3 scripts/validate.py`.

In the pull request, show one real prompt with the result before and after your change. Keep it to one skill per pull request.
