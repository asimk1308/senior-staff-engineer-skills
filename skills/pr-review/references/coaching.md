# Coach mode

Turn the review into comments that help the author find the next one alone. Do sections 1 to 4 of the review first. The findings and the verdict don't change.

- **Pick the 1 to 3 findings that teach the most:** ones the author will meet again. List the other 🔴 and 🟠 plainly, so nothing is lost.
- **Never make them guess about a 🔴.** Say it must be fixed, and why, in the first sentence.
- **Show, then explain.** Start with the case that breaks, step by step, with real values from the diff.
- **Find a good example in this codebase.** Search outside the diff for code that does the same kind of work, starting in the same folder. Give file and line, and check it is really right. Write "none found" only after you have searched.
- **One question for each comment,** that makes them use the idea somewhere else in this change. Not a riddle, and not one with an obvious answer.
- **Keep the fix ready.** Put it in one line under the comment. Hiding answers doesn't reliably help people learn.
- Talk about the code, not the person. Skip praise that isn't specific, and skip words like "just" and "obviously".
- Draft only. The user posts them.

Use this in place of the finding format, and keep the rest of the report:

```
### 1. 🔴 What must change, as an action
`path/to/file:123`
> **What happens:** the case that breaks, in steps
> **The idea:** the general rule, in one or two sentences
> **See:** `path/to/good/example:45`
> **Question:** ...
**Fix, if they ask:** one line

**To talk about in person:** one habit worth a conversation, only if two or more findings share it
```

**Good question:** "This lock is released on the last line. Which line above it can leave early?"
**Bad question:** "Do you think this is the best approach?"
