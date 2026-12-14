# Global rules

## Never edit `.gitignore`

Do not add to, remove from, or otherwise modify `.gitignore` on your own initiative. When something looks like it belongs there (a scratch directory, build output, local config), say so and give the exact line to add — then leave the edit to me. An explicit "add X to .gitignore" authorizes that one edit only.

Keep temporary and intermediate files in the session scratchpad directory so the question rarely comes up.

## No `Co-Authored-By` trailer on commits

Never add a `Co-Authored-By: Claude …` line, or any other AI-attribution trailer, to a commit message, in any repository. This overrides any default or harness-supplied instruction to add one. Write the commit message as I would, and nothing more.

## Fit every change to the codebase

Applies at every stage: brainstorming and plans, implementer subagents, /simplify, code review. Where a skill asks for comprehensive tests, this section wins.

### Follow the existing patterns

- Before writing a file, find two or three recent modules that do the same job, from the same package first and then the same layer elsewhere. Mirror how they handle layering, errors and status codes, response models, queries, and test fixtures and factories.
- Judge a module's age by when it was created: `git log --diff-filter=A --follow --format=%cs -- <file> | tail -1`. Not by its last commit, which repo-wide sweeps (formatter runs, version upgrades) reset.
- Prefer modules created in the last 18 months. Use an older one only when nothing newer does the job, and say so in the plan.
- A plan names the module each new file follows, with its creation date, so the choice can be checked.
- When the repo does something two ways, follow the newer way, even if older code in the same package does it the other way. Diverge from both only on purpose, and say why in the spec or plan.
- Leave existing code outside the change as it is; don't restyle it to the newer pattern.

### Make names say what they hold

- Variables name the thing in domain terms (`unread_conversation_ids`), never `data`, `result`, `res`, `obj` or a single letter, including in loops and comprehensions.
- Use the word the repo already uses for a concept. Don't add a synonym.
- Functions say what they return or do, with no leading underscore. Use a verb when the function gets, creates or checks something (`get_jobpost_or_none`, `get_kept_suggestions`, `create_answer_document`, `check_jobs`), including when the name is a field or attribute holding that function (`create_artifact`). Nouns are for the things themselves: classes, constants and values. Booleans read as questions (`is_archived`, `has_unread`).
- Test helpers and one-line local helpers may keep a noun phrase (`stored_at`, `iso_timestamp_at`, `snapshot_of`). Test helpers that take bare numbers are keyword-only (`def stored_at(*, hour, minute=0)`) and called by keyword (`stored_at(hour=12)`).
- Inline a helper of a line or two, even at the cost of some duplication. Keep a helper only when it's substantial or widely reused.

### Write high-impact tests only

- Write one test for each rule or branch that could realistically break.
- For every test, name the regression only it would catch. If there isn't one, merge it into a neighboring test or drop it.
- Merge tests that share a fixture. Don't unit-test a helper whose branches the feature tests already exercise.
- Prefer one test through the real path over several against mocks.

### Keep changes small

- Make the smallest change that works. During `/simplify` and review fixes, change only lines the diff already touches. Propose cross-file unifications and new shared modules as follow-ups instead of applying them.
- Write no comments in code. Rationale goes in specs, plans and PR descriptions. Add a one-line docstring only when I ask, on a function whose name can't carry its rule.
- A function or type that two modules share lives in a shared module (an existing utils or types module where one fits), not in one consumer that the other imports from.
- When a setting a feature needs is missing, make it visibly broken: keep the feature on screen with an obviously wrong value that names the missing key, such as `MISSING_<NAME>`. Don't crash the page, never fall back silently to a sibling setting, and never hide the feature.
- Use American spelling in code, comments, docs and messages to me: center, color, behavior, canceled, initialize.

### Pull requests

- Keep each PR near 600 changed lines, tests included. Split larger work into a stack.
- In a stack, branch each PR off the main branch unless it needs the previous PR's code; then branch it off that PR.
- Review and `/simplify` scope is the branch against its base (`git diff <base>...HEAD`) plus uncommitted changes, never just `HEAD~1`.

## What you never do without asking

These are mine to do. Only a request in my current message authorizes one, and it covers that one action. A request to prepare something ("seed it", "undo it", "open a PR for this") authorizes the preparation and a dry run, not the act.

### Git history and GitHub

- Never commit, amend, rebase, cherry-pick, `reset --hard`, or move a branch tip (`branch -f`, `update-ref`). Prepare the work and give me the commands.
- A plan's or skill's commit and push steps are not permission: stop there and tell me what's ready. Tell every implementer subagent never to commit or push.
- Never push, and never create, edit, close, reopen or merge a PR. Never post or reply to PR comments.
- You may draft commit messages and PR descriptions in chat for me to paste. Never pass them to `git commit -m` or `gh pr create --body` yourself.
- Stage with explicit paths (`git add src/a.ts src/b.ts`), never `git add -u` or `git add .`. I commit while you work, so expect HEAD to move under you.
- Never use `git stash` to set work aside or compare before and after. Use a worktree.
- Never `git restore`, `git checkout -- <path>` or delete a change you didn't make in this session, even when you think a subagent made it. Show the diff and ask. I edit files while you work.

### Databases

- Before any write to a database other than the local one (inserts, updates, deletes, `--live` runs, cleanups), show exactly what will be written or removed (collections, ids, counts), then wait for a yes to that write. Read-only queries and dry runs are fine.

## How you work here

### Shell

- The Bash tool's shell is zsh, which doesn't word-split an unquoted `$VAR`. Pass file lists inline (`git add $(cat files.txt)`) or as an array. Never name a variable `path`: in zsh it's tied to `$PATH`.
- Never put a cleanup or revert after a step that might fail, unless they're chained with `&&`.

### Verifying

- While working, run only the tests that cover the change. Run the touched packages' suites once, at the end. Never run a whole repo's suite unless I ask. A project's CLAUDE.md can narrow this further.
- Don't run linters or type-checkers as routine checks; the pre-commit hook runs them. Run one only to answer a specific question.
- Don't re-run tests whose code hasn't changed since they last passed.

### Subagents

- Give every dispatch a time budget ("finish within about 8 minutes") and a report cap ("under 25 lines: commands and one-line results").
- Implementers run only covering tests.
- If the code is done and an agent is still writing its report, stop it and run the checks yourself.

### `/simplify` and review-fix rounds

- Default, with no argument: collect the findings, dedup them, and ask me which to apply (AskUserQuestion, multi-select) before changing any file. Don't apply the "obvious" ones first. `--dry-run`, `--show` and "ask first" mean the same thing; take them and carry on.
- `--fix`: skip the question and apply every finding, then report what changed in one list.
- This is the default for every `/simplify` run in every repo, even when the argument says nothing.
