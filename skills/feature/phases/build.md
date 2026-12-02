# Step 5: Build

## Setup

- In a resumed session or after compaction, read `CHECKPOINT.md`, the ticket's plan, Decisions and the spec's "Rules every ticket follows". In the session that just planned the ticket they are already in context.
- Get onto the ticket's branch, using the name in its Tickets row exactly as given:
  - already on it: continue
  - it exists: `git switch <branch>`
  - otherwise: `git switch -c <branch> <base>`, with the base from the same row

  If the row has no branch name yet, stop and ask for it; never make one up.

## Loop

For each test in the plan:

1. Write the test through the real path the spec names, with data that fails under each plausible wrong implementation.
2. Run it alone and see it fail for the right reason.
3. Write the code, mirroring the module the plan names.
4. Run it alone and see it pass.
5. Run the size check.

Run tests with the checkpoint's test command, as the project CLAUDE.md says.

Always work inline. Don't hand tests to subagent-driven-development or other implementer skills: they commit, open worktrees and skip pauses.

## Pauses

Pause where the tier says. For a pause after every test, keep the row's Step as `Build <n>/<total>`.

At a pause, update `CHECKPOINT.md` and say what is ready for the user to commit. Then wait. The user may edit the code or run `/simplify`. Before continuing, read what they changed with `git status` and `git diff` (or `git show` if they committed), opening whole files only where a hunk needs context.

## Size check

Count total changed lines against the ticket's base, tests included: the insertions plus deletions of tracked changes, and the lines of new files. Run both in one call:

```bash
git diff --shortstat <base> -- ':!.claude/docs'
git ls-files -z --others --exclude-standard -- ':!.claude/docs' | xargs -0 cat | wc -l
```

Once the sum passes ~600, stop before the next test:

- Propose a split point. The work done so far ships as this PR if it merges and deploys alone. The rest becomes a new ticket, cut by the split rules in [SKILL.md](../SKILL.md#stacks).
- If the work so far can't ship alone, say what the smallest shippable cut is and how far it is.
- Once the user decides, record it in Decisions and add the new ticket to the Work breakdown and the Tickets table.
- Draft a Shortcut ticket for the split-off work from [references/shortcut-ticket.md](../references/shortcut-ticket.md), and suggest a narrower title for the current ticket if its scope shrank. The current branch keeps its name. The new ticket's id and branch name are collected before its Build starts.
- Stop the loop. Finish the shippable part only: run the touched packages' suites and go to Done.

A ticket the user lets run over budget is recorded in Decisions with the reason.

## When the spec is wrong

Stop at the point the code disagrees with the spec. Show what the spec says, what the code needs, and your recommendation. Once the user decides, add a line to Decisions, update the spec and the ticket's plan, and continue from the same point.

## Done

- The ticket's tests pass.
- The touched packages' suites pass.
- Every plan item is either done, moved to a later ticket, or recorded as dropped in Decisions.
- The ticket's line count is recorded in its Tickets row.

Set the ticket's row to `Walkthrough`.
