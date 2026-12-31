# Research behind these skills

Each skill was checked in December 2026 against three things: Anthropic's official guidance for writing skills, the skills in the most-starred public repos, and published research. This page says what we found, what changed and how far to trust it.

**None of this proves the skills work.** That needs the tests in [`evals/`](evals/README.md), and no results are published yet.

## Do skills help at all?

| Finding | What we did |
|---|---|
| [SkillsBench](https://arxiv.org/abs/2602.12670), 7,308 runs: hand-picked skills raised the pass rate by 16 points on average, but only 4.5 in software engineering, and 16 of 84 tasks got worse | Test with and without each skill, and count mistakes as well as successes |
| Same study: focused skills beat long, complete ones, and skills that models wrote for themselves didn't help on average | Kept skills short, moved detail in `merge-check` to files loaded on demand. AI helped write these skills, so testing matters even more |
| [Anthropic's guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): concrete examples, checks the agent can run, detail in separate files, at least three tests | Added good and bad examples. Every skill now has a test, but most have only one so far |

## What changed in each skill

| Skill | Evidence | Change |
|---|---|---|
| `pr-review` | [Toronto, OSDI 2014](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan): in five large distributed systems, 92% of catastrophic failures came from badly handled errors | Reads error paths first |
| `pr-review` | [Zurich and others, 2022](https://arxiv.org/abs/2208.04259): files shown later in a review get less attention | Already read the riskiest files first. Kept |
| `pr-review` | [2026 study](https://arxiv.org/abs/2603.00539): AI reviewers often say correct code is wrong. [Another](https://arxiv.org/abs/2607.03316) found developers accepted 36% of one AI reviewer's comments | Each finding needs the requirement it breaks or the input that proves it |
| `pr-review`, `design-review` | [Google DeepMind and Illinois, 2023](https://arxiv.org/abs/2310.01798): models struggle to correct themselves without outside feedback | Already settled findings with a fact, not a second opinion. Kept |
| `blast-radius` | [Purdue, Chicago and Toronto, SOSP 2021](https://www.cs.purdue.edu/homes/yonglezh/pub/upgrade-sosp21.pdf), 123 upgrade failures in 8 distributed systems: about 63% came from two versions disagreeing over data, 60% of those through stored data and 40% through messages | Searches stored data and messages first, and checks old reader with new data and the reverse |
| `blast-radius` | [Klagenfurt, 2024](https://arxiv.org/abs/2311.08175), 17 interviews in 11 companies: 14 people called manual impact analysis error-prone, 7 said consumers might be unknown, and only 3 of the 13 using events documented them | Looks for readers that never use the name, and always lists what it couldn't search |
| `flow-explainer` | [Carnegie Mellon, ICSE 2010](https://memphis-cs.github.io/comp-7085-8085-2012-fall/papers/LaToza2010ICSE.pdf): in a lab study, half the bugs developers added came from wrong ideas about which code leads to which | Explains by following flows, not by listing folders |
| `flow-explainer` | [Hamburg and Vienna, SANER 2024](https://arxiv.org/abs/2401.04446), 24 people: a data flow diagram linked to the code helped them answer security questions about microservices | Every link carries the sending and the receiving line |
| `flow-explainer` | [2026 study](https://arxiv.org/abs/2603.21178), 340 repos: a general coding agent drew too many parts, at too low a level. Data flow and control flow views worked best | 3 to 7 flows, at most 12 boxes |
| `flow-explainer` | [2026 study](https://arxiv.org/abs/2604.08293), 22 people: diagrams were the most liked part of AI-written docs and the most often wrong | Tries to disprove each arrow before drawing |
| `pr-explainer` | [Microsoft Research, 2013](https://doi.org/10.1109/ICSE.2013.6606617): understanding the change is the main challenge in code review | A separate skill for explaining, so `pr-review` can stay on bugs |
| `pr-explainer` | [2026 study](https://arxiv.org/abs/2601.04886) of 23,247 pull requests by AI agents: few descriptions (1.7%) badly mismatched the code, but the most common mismatch was a change that was never made | Checks every claim in the description and lists what isn't in the code |
| `pr-explainer` | [2024 study](https://arxiv.org/abs/2406.14836): about a fifth of the code comments written by the best model tested said something wrong | Checks that each name exists and does what the text says |
| `pr-explainer` | [Hannover and others, 2017](https://tobiasbaum.github.io/rp/optimalordering.pdf): related parts belong together, and background comes first. The authors had not tested the theory directly | Follows the request, not the file list |
| `pr-explainer` | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch10.html): one purpose and one main audience for each document | Two explanations, each opening with its reader, purpose, date and commits |
| `pr-explainer` | Practice, not a study: the [C4 model](https://c4model.com/diagrams/notation) asks for a title and key on every diagram, and [Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/linear-walkthroughs) has agents pull snippets with a command | Both are rules in the skill |
| `simplify-code` | [2026 study](https://arxiv.org/abs/2602.15761): existing tests miss behaviour changes in AI refactoring | Passing tests no longer count as proof. Compares old and new |
| `simplify-code` | [2024 study](https://arxiv.org/abs/2411.04444): replaying AI refactorings through proven tools made them safer | Prefers refactoring tools for renames and moves |
| `merge-check` | [Google SRE](https://sre.google/workbook/postmortem-analysis): new binaries triggered 37% of outages and config changes 31% | Already treated config as a release. Kept, and added growing in steps |
| `system-design`, `merge-check`, `performance-tuning`, `incident-postmortem` | [OSDI 2022](https://www.usenix.org/conference/osdi22/presentation/huang-lexiang): some outages outlive their trigger, and retries kept over half of those studied going | Asks what keeps a problem going, and whether the system recovers by itself |
| `system-design`, `design-review`, `migration-plan` | [Cambridge, 2019](https://queue.acm.org/detail.cfm?id=3321612): how event logs keep several data stores consistent where distributed transactions fall short | Write once and feed other systems from a log or outbox |
| `system-design`, `migration-plan` | [Oxford, 5,392 IT projects](https://arxiv.org/abs/2210.01573): most cost overruns are small, but a few are extreme | Starts estimates from past work, uses small steps and sets a stop limit |
| `incident-postmortem` | [MIT, system safety course](https://ocw.mit.edu/courses/16-63j-system-safety-spring-2016/d2501c7b1ce13719f38812e6d249dbee_MIT16_63JS16_LecNotes6.pdf): looking for one root cause, hindsight and blame all hide why accidents happen | Drops the single root cause, asks what people could see at the time |
| `incident-postmortem` | [Google SRE](https://sre.google/workbook/postmortem-culture/): vague actions that all have equal priority don't get results | Actions are ordered, checkable, and include prevention |
| `debug-root-cause` | Practice, not a study: the debugging skills in [mattpocock/skills](https://github.com/mattpocock/skills) and [obra/superpowers](https://github.com/obra/superpowers) both insist on reproducing first | One fast, exact failing command before any theory |
| `story-splitter` | [Google's review guide](https://google.github.io/eng-practices/review/developer/small-cls.html): about 100 lines is reasonable, 1,000 is usually too large | Already matched. No change |

## Limits

- Several AI studies are preprints, and they tested models that are now older.
- Some studies cover people or large distributed systems, not AI agents on small services. Applying them here is our judgement.
- A famous university doesn't make a finding right. We picked studies for fit and evidence.
- We read abstracts and key sections, not every paper in full.

Found a better study, or one that disagrees? Please open an issue.
