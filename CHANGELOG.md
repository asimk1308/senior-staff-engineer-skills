# Changelog

## 2.10.0 - 2026-12-31
- New skill, blast-radius: finds everything that reads what a change touches, across services and stored data, says what breaks or goes silently wrong, and gives a safe order.
- New skill, code-history: finds why old code is there, separates stated reasons from guesses, and checks if the reason still holds.
- New skill, production-readiness: a go or no-go for a whole service before launch or a traffic jump.
- New skill, staff-engineer: runs work that crosses services or teams with the other skills. ticket-to-pr stays the path for one ticket.
- design-review: a real pre-mortem in place of one line.
- pr-review: say "coach" for comments that teach the author.
- merge-check and ticket-to-pr hand over to the new skills instead of repeating them.
- Tests can now include version history.

## 2.9.0 - 2026-12-31
- flow-explainer: covers a platform spread over several repos, and lists which ones it read, read partly or couldn't open.
- flow-explainer: the document now has a functional part and a technical part. It can also write a set of documents or a prioritised backlog.
- flow-explainer: describes the whole system as it is now. Commit, branch and date are optional.

## 2.8.0 - 2026-12-30
- New skill, ticket-to-pr: takes a story, bug or slow feature from ticket to a reviewed, merge-ready change with the other skills. Asks open questions first in plain words, picks a flow by size, stays in scope, and saves a lesson only when you agree.

## 2.7.0 - 2026-12-30
- New skill, flow-explainer: explains an existing system through its major flows, for business and engineering readers, and checks both ends of every link.
- Added an example document for Spring PetClinic Microservices.

## 2.6.0 - 2026-12-30
- New skill, pr-explainer: explains a pull request, ticket or feature end to end, once in plain words and once for reviewers. Lists what the description claims but the code doesn't do.

## 2.5.0 - 2026-12-30
- Every agent now shows the asimkhan prefix. Skills installed with `npx skills` are named `asimkhan-pr-review` and so on. If you installed them before, remove the old copies and run `npx skills add` again.
- Plugin installs are unchanged: `/asimkhan:pr-review`.
- README and website show plugin installs for GitHub Copilot and Codex.

## 2.4.0 - 2026-12-30
- The plugin is now called asimkhan, so skills run as `/asimkhan:pr-review`. If you installed it as asim-khan, uninstall that and run `/plugin install asimkhan@asimk1308-skills`. Skill names are unchanged.
- README and website show the Claude Code plugin install first.

## 2.3.1 - 2026-12-30
- Skills describe steps in plain words instead of naming commands and agent files, to meet the Claude directory's rules.
- "Deep" reviews now do a second full read instead of starting another agent.

## 2.3.0 - 2026-12-30
- Written for every software engineer, not only senior and staff.
- Added plugin files for Codex and Cursor, and an icon.
- Added website files in `docs/`, one page per skill.

## 2.2.0 - 2026-12-30
Checked every skill against official guidance, the most-starred skill repos and published research. See RESEARCH.md.
- pr-review: reads error paths first, merges overlapping lists, and guards against calling correct code wrong.
- simplify-code: no longer treats passing tests as proof, and prefers refactoring tools for renames and moves.
- merge-check: migration and security checks moved to reference files that load only when needed. New overload check.
- system-design, design-review and migration-plan: changes written to two systems, recovery after overload, and estimates based on past work.
- debug-root-cause: a fast, exact, repeatable failing command comes before any theory.
- performance-tuning and incident-postmortem: look for what keeps a problem going after its trigger is gone.
- Every skill now has at least one test case.

## 2.1.0 - 2026-12-30
- The Claude Code plugin is now called asim-khan, so skills run as `/asim-khan:pr-review`. If you installed the plugin before, install it again under this name. Skill names are unchanged.
- Added evals: planted bugs in four languages, reviewed with and without the skills.

## 2.0.0 - 2026-12-30
- Renamed the repo from backend-agent-skills to senior-staff-engineer-skills. Old GitHub links redirect. If you installed the Claude Code plugin, install it again under the new name.
- New skills: debug-root-cause, incident-postmortem and migration-plan.
- Renamed design-doc to system-design.
- Removed linkedin-posts, which didn't fit an engineering collection.

## 1.1.0 - 2026-12-30
- All skills now work with any language. They detect the language, framework and database from the code instead of assuming Java, Spring and MySQL.
- `merge-check` covers MySQL, PostgreSQL and schemaless migrations.

## 1.0.0 - 2026-12-30
- First release: story-splitter, design-doc, design-review, simplify-code, pr-review, merge-check, performance-tuning and linkedin-posts.
