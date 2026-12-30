# Evals

Do these skills help? Each case is a small change with three planted bugs and one trap, which is correct code that looks wrong. The script asks Claude Code to review the change twice, with and without the skills, then a second model counts the bugs found and the false claims.

| Case | Planted bugs | Trap |
|---|---|---|
| `python-orders` | cache leaks across tenants, shared default list, failed import marked done | errors collected on purpose |
| `typescript-webhooks` | new idempotency key per retry, `forEach` with async, zero treated as missing | loop that looks endless |
| `go-sync` | data race on a map, lost errors, leaked response body | loop variable, safe since Go 1.22 |
| `java-refunds` | `BigDecimal.equals`, boxed `==`, two transactions instead of one | connection that looks leaked |

## Run it

You need Python 3.9+, git and Claude Code, signed in. It uses your Claude usage.

```bash
python3 evals/run.py --case go-sync     # try one case first
python3 evals/run.py --runs 3           # all cases, three times each
```

Each run is two calls per side: one review and one grading. So `--runs 3` makes 48 calls. Reviews and scores are saved in `evals/results/`.

## Read the results fairly

- Only `pr-review` is tested so far.
- Four small cases are a check, not a benchmark. Results change between runs, so use `--runs 3` or more.
- The grader is a model and can be wrong. Read the saved reviews before you quote a number.
- The cases were written by the author of the skills. New cases from other people are very welcome.
- Publish the misses too.

## Add a case

Copy a folder in `cases/`. Put the starting code in `base/`, the changed files in `change/`, and the answers in `case.json`. Don't leave hints in names or comments.
