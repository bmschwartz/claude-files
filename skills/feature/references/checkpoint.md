# CHECKPOINT.md

The one place that answers "where am I?" after compaction or in a new session. Overwrite it at every step change; don't append.

Status is one of `active`, `shelved`, `completed`, `abandoned`; a new checkpoint starts `active`. The feature's `Step` is one of `Research`, `Decide`, `Spec`, `Tickets`. Once it reaches `Tickets`, each ticket's row carries its own Step: `Build` (or `Build <n>/<total>` with a pause after every test), `Walkthrough`, `Review`, `Hand off` or `done`. The current ticket is the first row that isn't `done`.

```markdown
# Checkpoint: <feature>
Status: active
Step: <feature step>
Test command: <from the project CLAUDE.md, or where it came from>
Notes: <one or two sentences of recovery context>

## Tickets
| # | Title | Shortcut | Tier | Branch | Base | Step | Lines (est. / actual) |
|---|-------|----------|------|--------|------|------|-----------------------|

## Plan
<Only when there is no spec.md: files and the module each mirrors, tests with the regression each catches, deploy steps.>

## Decisions
<Only when there is no spec.md: lines in the spec template's Decisions format.>

## Review tally
| Ticket | Step | Reviewer | Raised | Applied |
|--------|------|----------|--------|---------|
```

- **After compaction:** if you can't recall the step, the ticket or the files involved, read `CHECKPOINT.md`, then Decisions and the current ticket's plan.
- **Shelving or abandoning:** set `Status`. Leave the files in place.
