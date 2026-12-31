# Evals

Do these skills help? The script gives Claude Code the same task twice, with and without the skills. A second model then counts the points it got right and the traps it fell into.

**Code review:** each case has three planted bugs and one trap, which is correct code that looks wrong.

| Case | Planted bugs | Trap |
|---|---|---|
| `python-orders` | cache leaks across tenants, shared default list, failed import marked done | errors collected on purpose |
| `typescript-webhooks` | new idempotency key per retry, `forEach` with async, zero treated as missing | loop that looks endless |
| `go-sync` | data race on a map, lost errors, leaked response body | loop variable, safe since Go 1.22 |
| `java-refunds` | `BigDecimal.equals`, boxed `==`, two transactions instead of one | connection that looks leaked |

**Every other skill** has one case: a short task, 4 to 6 points a good engineer would get right, and a trap or two. They are named after the skill, such as `debug-root-cause`. `flow-explainer` has a second one, `platform-parcels`, for a system spread over several repos. `design-review` has two for its pre-mortem, `design-premortem` and `premortem-links`. `production-readiness` has a harder one, `production-hidden`. The coach mode of `pr-review` has `pr-coach`.

## Run it

You need Python 3.9+, git and Claude Code, signed in. It uses your Claude usage.

```bash
python3 evals/run.py --case go-sync     # try one case first
python3 evals/run.py --skill pr-review  # every case for one skill
python3 evals/run.py --runs 3           # all cases, three times each
```

Each case takes 4 calls: an answer and a grading for each side. So one run of all 25 cases is 100 calls, and `--runs 3` is 300. Answers and scores are saved in `evals/results/`.

## Read the results fairly

- Most skills have a single case. Twenty-five small cases are a check, not a benchmark. Results change between runs, so use `--runs 3` or more.
- The grader is a model and can be wrong. Read the saved answers before you quote a number.
- The cases were written by the author of the skills. New cases from other people are very welcome.
- If a skill doesn't beat plain Claude, that is a result too. Publish it.

## Add a case

Copy a folder in `cases/`. Put the starting code in `base/` and the changed files in `change/`, if there is any code, and the task and answers in `case.json`. Test the outcome, not whether the answer uses the skill's wording. If the task needs version history, add `history/`: one folder for each later commit, in name order, with the whole repo in `files/` and the message in `message.txt`. Don't leave hints in names or comments.
