# Writing a set of documents

Do the scoping, tracing and checking once for the whole system, then write. Tracing per document makes them contradict each other.

## The set
| Document | Reader | Holds |
|---|---|---|
| Functional overview | business, product, support | Scope in one line, In one minute, What people can do, Major flows |
| Technical architecture | engineers, operations | Scope table, The parts, every flow that crosses repos, Links between parts, Running it |
| One per repo, only if asked for or its own flows need it | the team that owns it | Its job, entry points, data it owns, flows that stay inside it, links in and out |

- **One home per fact.** A flow that crosses repos lives in the technical architecture. Repo documents link to it and never retell it.
- Use the same flow names in every document, so a reader can go from the business view to the code.
- A repo you couldn't read gets no document. List it as a gap.
- Put "Not clear from the code" in the technical architecture, and business questions in the functional overview too.

Start the set with an index:

````
# <System> documentation
| Repo | Read | Documents that cover it |
| Document | Reader | Status: written, planned, blocked |
````

## If the user wants a backlog
Order by what a reader loses without the document: flows with money, legal or data-loss effect first, then flows that cross the most repos, then what new people ask most. Don't order by recent commits.

| Priority | Document | Reader | Repos and flows | Blocked by |
|---|---|---|---|---|

Give flows that cross repos their own rows, or nobody will own them. Each row must be something one person can finish. "Blocked by" names the missing repo access or the question to answer, and who can clear it.

## Save
Use the folder the user gave. If they gave none, propose one and ask before writing into a repo. File names say the subject, such as `functional-overview.md`, with no commit or date.
