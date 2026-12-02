# Shortcut ticket draft

One draft per PR-sized chunk of work. Shortcut generates the branch name from the ticket id and title (`sc-<id>/<title slug>`), and its first five or six words become the branch slug, so put the distinguishing words first.

The ticket says what changes and why, never how. Write it for someone who will never open the code.

```markdown
**Title:** <prefix used by the feature's earlier tickets, e.g. "V1 Flask:"> <what changes, distinguishing words first>

**Why**
<One or two sentences: the problem, and who has it.>

**What**
- <A behaviour someone can observe once this ships: what a caller can request, what a user sees, what stops happening.>

**Not in this ticket**
- <A related behaviour a later ticket delivers, or "None.">
```

- Three to six bullets under What. Fewer is better.
- Leave out files, classes, functions, queries, indexes, models, test plans, deploy steps and line estimates. They belong in the spec and the PR.
- Describe other tickets by what they deliver, never by spec-internal ids ("Ticket 2").
