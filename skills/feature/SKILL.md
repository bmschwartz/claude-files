---
name: feature
description: Use when the user runs /feature to plan and build a feature, a single ticket, or a stack of tickets, or to resume one that has a CHECKPOINT.md under .claude/docs.
disable-model-invocation: true
argument-hint: "[--tier pattern|standard|critical] [--resume <feature dir> [<ticket #>]] [description | ticket | spec path]"
model: opus
allowed-tools: Read, Grep, Glob, Write, Edit, Bash(git status*, git diff*, git log*, git show*, git rev-parse*, git merge-base*, git ls-files*, git branch*, git switch*, mkdir *, date *, python3 *learnings.py*)
---

# Feature

> **v2.0.0**

## Principles

- **Research answers what the code can; the user decides the rest.** Never ask the user something a search, a `git log` or a test run would answer.
- **Process scales with risk.** The tier, not habit, decides how much planning and review a change gets.
- **The user reads every change** through the walkthrough before any automated review.
- **The user owns every outward step:** Shortcut tickets, commits, pushes, PRs, PR descriptions, comments, remote database writes. You prepare and draft them; never commit or push.
- **Lessons become checks.** A finding that recurs is turned into a test, lint or shared helper where possible; prose rules are for judgment calls only.

## Tiers

This table is the only place tiers differ. Propose a tier with a one-line reason after Research; the user confirms or changes it. A `--tier` argument counts as confirmed. A change touching anything in the Critical row is Critical unless the user says otherwise.

| | Pattern | Standard | Critical |
|---|---|---|---|
| **Use for** | Follows a module the user already reviewed, typically tickets 2+ of a stack | New shape: a new endpoint, query or model | Money, migrations and backfills, raw or whole-array writes, auth, anything touching a remote database |
| **Spec** | None: steps 2 and 3 are skipped | `spec.md`, one `grill-me` pass on open decisions, one spec review | As Standard, plus a second `grill-me` pass on the finished spec |
| **Deploy steps** | As planned | As planned | Each also says how to roll it back |
| **Build pause** | End of the ticket | End of the ticket | After every test in the plan |
| **Review** | Invoke the built-in `code-review` skill (not the `code-review:code-review` plugin) with `medium <base>` | User runs `/deep-review --type code --no-external --verdict-only <base>` | User runs `/deep-review --type code --verdict-only <base>` (external reviewers are its default) |

## Flow

| Step | File | Ends when |
|------|------|-----------|
| 1. Research | [phases/plan.md](${CLAUDE_SKILL_DIR}/phases/plan.md) | **User confirms** size, tier and claims |
| 2. Decide | [phases/plan.md](${CLAUDE_SKILL_DIR}/phases/plan.md) | **User has answered** every open decision |
| 3. Spec and plan | [phases/plan.md](${CLAUDE_SKILL_DIR}/phases/plan.md) | **User approves** each spec section, then the spec |
| 4. Tickets | [phases/plan.md](${CLAUDE_SKILL_DIR}/phases/plan.md) | **User pastes** each ticket's Shortcut id and branch name |
| 5. Build | [phases/build.md](${CLAUDE_SKILL_DIR}/phases/build.md) | Tests and touched suites pass; **user** has had the tier's pause, and decides any split past ~600 lines |
| 6. Walkthrough | [phases/review.md](${CLAUDE_SKILL_DIR}/phases/review.md) | **User approves** it |
| 7. Review | [phases/review.md](${CLAUDE_SKILL_DIR}/phases/review.md) | **User commits**, runs the review where the tier says so, and decides every finding |
| 8. Hand off | [phases/review.md](${CLAUDE_SKILL_DIR}/phases/review.md) | **User approves** each learning check or rule |

Bold marks where you stop for the user; everywhere else, keep going. Steps 5 to 8 repeat per ticket. Read a phase file when entering its step.

## Stacks

Every PR stays near **600 changed lines, tests included**. That is what the reviewer reads. A feature over budget becomes a stack. **Split rules:**

- Each PR merges and deploys on its own. No code waiting on a caller that a later PR adds.
- The first PR sets the shape: the contract, shared helpers and one complete slice. Later PRs add slices that copy it.
- Cut along a seam the contract already has (a response section, a filter, an endpoint), not by layer (models in one PR, the API in the next).
- Migrations and backfills get their own PR.
- Each ticket names its dependencies and its line estimate.

Then:

- Ticket 1 is usually Standard. It sets the shape that later tickets copy, so they are usually Pattern.
- Each ticket's base is the main branch, or the previous ticket's branch while that PR is unmerged.
- Run each ticket in its own session: `/feature --resume <feature dir> <ticket #>`. Only the session working a ticket writes its row in `CHECKPOINT.md`.
- Before the last PR merges, run one review across the whole stack (see [phases/review.md](${CLAUDE_SKILL_DIR}/phases/review.md)).

## State

Feature files live in `.claude/docs/<YYYY-MM-DD>-<slug>/`: `spec.md` (Standard and Critical), `CHECKPOINT.md` and `walkthroughs/`. They are working files, not part of the PR. Formats: [references/spec-template.md](${CLAUDE_SKILL_DIR}/references/spec-template.md), [references/walkthrough-template.md](${CLAUDE_SKILL_DIR}/references/walkthrough-template.md), [references/checkpoint.md](${CLAUDE_SKILL_DIR}/references/checkpoint.md), [references/shortcut-ticket.md](${CLAUDE_SKILL_DIR}/references/shortcut-ticket.md).

- **Decisions** means the spec's Decisions section, or `CHECKPOINT.md`'s when the feature has no spec.
- **The ticket's plan** means its Work breakdown entry in the spec, or `CHECKPOINT.md`'s Plan section when there is no spec.

**Startup:**
- With `--resume <dir> <ticket #>`, read its `CHECKPOINT.md` and continue that ticket from the Step in its row.
- With `--resume <dir>` alone, continue from the feature's `Step:`; once that is `Tickets`, continue the first ticket whose row isn't `done`.
- Otherwise run `grep -l "^Status: active" .claude/docs/*/CHECKPOINT.md`. If any match, ask: resume one of them, or start new.
- Starting new goes to Research.
