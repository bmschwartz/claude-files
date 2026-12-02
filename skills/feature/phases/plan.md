# Steps 1–4: Research, Decide, Spec and plan, Tickets

## 1. Research

Answer everything the code can answer before asking the user anything. Run independent searches in parallel; use `Explore` subagents for wide sweeps and keep their conclusions, not their file dumps.

Produce, in chat:

1. **Claims checked against the code:** a table of every assumption the request, ticket or PRD makes, with a verdict (**Yes** / **No** / **Mostly** / **Probably not**) and the evidence (`file:line`, a query count, a measured number). Include what can dangle or be deleted, what is optional, and what existing code the feature reuses.
2. **Modules to mirror:** for each file the change will add, the modules it mirrors, chosen as the global CLAUDE.md's "Follow the existing patterns" section says. Get every candidate's creation date in one call:
   `for f in <candidates>; do printf '%s ' "$f"; git log --diff-filter=A --follow --format=%cs -- "$f" | tail -1; done`
3. **Rules that apply:** the project CLAUDE.md sections this change touches (promoted learnings already live there), plus the active learnings whose scope matches the files it will add or edit:
   `python3 ~/.claude/skills/deep-review/scripts/learnings.py match <repo-relative path> ...`
   It prints one line per learning, most severe first, with the file's path; planned files that don't exist yet match too. Open only the ones that bear on the change.
4. **Test command** from the project CLAUDE.md. If it names none, take it from the project's manifest, Makefile or CI config, and say where it came from.
5. **Open decisions:** only what the code cannot settle, such as scope, product behaviour and trade-offs. Give a recommendation for each.
6. **Size:** an estimate of total changed lines, tests included, from the files you expect to change and the size of the modules they mirror. Over budget, propose a stack: the tickets, cut by the split rules in [SKILL.md](../SKILL.md#stacks), each with its estimate.
7. **Tier proposal** with a one-line reason, per ticket when it's a stack.

Stop for the user to confirm the size, the tier and the claims. Then create `.claude/docs/<YYYY-MM-DD>-<slug>/` and write `CHECKPOINT.md`, with the Tickets table filled from the size estimate.

- **Standard and Critical:** also write a `spec.md` skeleton holding the claims table and an empty Decisions section. Set `Step: Decide`.
- **Pattern:** skip item 5. Write the ticket's plan (step 3, item 2) into `CHECKPOINT.md`'s Plan section, or point to the ticket's Work breakdown entry when the stack already has a spec. Set `Step: Tickets` and go to step 4.

## 2. Decide

Invoke the `grill-me` skill on the open decisions list, not on the whole design. It already explores the code instead of asking; the claims table means it should rarely need to. Record each answer as one line in Decisions, in the template's format. A decision recorded here is settled: later steps and ticket sessions never ask it again.

Set `Step: Spec`.

## 3. Spec and plan

1. Draft the whole `spec.md` before presenting any of it.
2. **The plan is light.** The Work breakdown lists, for each ticket, its files (with the module each mirrors), its tests (each with the one regression only it catches) and its deploy steps. No implementation code; the code is written once, in Build.
3. **Check the Work breakdown against the budget.** Estimate each ticket from its plan and split any ticket over ~600 lines again.
4. Present the spec **one section at a time**, with the code snippets each section depends on. Revise until the user approves that section, then move on.
5. **Spec review.** Ask the user to run `/deep-review --type spec --verdict-only <spec path>`. Read the findings from the `REVIEW_SUMMARY.md` it reports, recommend apply or skip for each, and apply what the user accepts. Run the tier's second `grill-me` pass here, asking only "what is missing or contradictory?"
6. Stop for spec approval. Set the spec's Status to approved and `Step: Tickets`.

## 4. Tickets

1. For each ticket without a Shortcut ticket, draft one from [references/shortcut-ticket.md](../references/shortcut-ticket.md) and show the drafts in chat. When the request named an existing ticket or branch, record it instead of drafting.
2. Stop while the user creates them and pastes back each ticket's id and the branch name Shortcut generated.
3. Record each id, branch and base in its Tickets row, and set ticket 1's row to `Build`.
4. For a stack, give the user each ticket's resume command (see [SKILL.md](../SKILL.md#stacks)).
