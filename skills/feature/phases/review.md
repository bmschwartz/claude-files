# Steps 6–8: Walkthrough, Review, Hand off

## 6. Walkthrough

Write `<feature dir>/walkthroughs/<ticket #>.md` from [references/walkthrough-template.md](../references/walkthrough-template.md), creating `walkthroughs/` if needed. Present it in chat one section at a time, in its reading order, and answer questions.

A code change the user asks for goes back through Build: a failing test first when it changes behaviour, the covering tests, and the size check. Then update the walkthrough section it touched.

Stop when the user approves the walkthrough. Set the ticket's row to `Review`.

## 7. Review

Ask the user to commit everything the review should see: the reviews diff `<base>...HEAD`, which leaves out uncommitted work. Then run the tier's review, with `<base>` from the ticket's row.

Suggest `/simplify` only when the walkthrough showed a specific smell (duplication, a helper that should be inlined, a pattern that diverges from its mirror module). Name the smell.

**Triage:** read the findings, from `code-review`'s output or from the `REVIEW_SUMMARY.md` in the round directory `/deep-review` reports. List every finding in one table:
- severity
- a one-line summary
- your recommendation: apply, skip, or apply differently, with a reason

The user decides each finding.

- A behavioural fix starts with a failing test that reproduces the finding.
- Other fixes are applied directly.

After fixing, re-run only the tests the fixes touch, then the size check. Ask for a second review round only when a fix changed behaviour: the same command with `--changed-only`, after the user commits the fixes.

**Stack review:** before the last PR of a stack merges, ask the user to run `/deep-review --type code --verdict-only <ticket 1's base>` from the last ticket's branch. It catches what no single PR shows: contracts that drifted between tickets, duplicated helpers, a spec section no ticket implemented.

Set the ticket's row to `Hand off`.

## 8. Hand off

1. **PR description:** fill the walkthrough's PR description section and show it in chat for the user to paste.
2. **Tally:** record each review step's findings in `CHECKPOINT.md`: how many were raised and how many applied, per step and per reviewer. This is how the user prunes steps that don't pay.
3. **Learnings:** take the `learning_candidates` from the verdict block you read at triage (none for the `code-review` skill). Write each with `python3 ~/.claude/skills/deep-review/scripts/learnings.py`, using the commands and arguments in deep-review's [learning-extraction protocol](../../deep-review/protocols/learning-extraction.md). Before writing:
   - A recurrence: propose a **check** first. That is a test that fails on the bad pattern, a lint, or a shared helper that makes the right way the only way.
   - A promotion: propose a CLAUDE.md rule only when the lesson is a judgment call no check can encode.
   - The user approves each one.
4. **Checkpoint:** set the ticket's row to `done`. If no ticket is left, set `Status: completed`.
