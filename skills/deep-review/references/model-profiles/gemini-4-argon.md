---
key: gemini-4-argon
verified_against: gemini-4-argon-medium
checked: 2026-10-29
order: [severities, output, context, dimensions, exploration, task]
tool_call_limit: 80
sources:
  - https://ai.google.dev/gemini-api/docs/prompting-strategies
  - https://ai.google.dev/gemini-api/docs/gemini-3
  - https://ai.google.dev/gemini-api/docs/latest-model
---

## Rationale

- Section order, the anchor phrase before the task, the illustrative finding and the request for full detail are carried over from `gemini-3.8-flash`, which follows Google's Gemini 3 guidance: critical constraints first, long context in the middle, the task last. These choices have not been re-checked against Gemini 4–specific guidance yet.
- `tool_call_limit: 80` is enforced by `run_reviewers.py`, not left to the model. On 2026-10-29 (plan review, `master/20261029-133111-plan`) argon-medium and argon-high both timed out at 900s with 192 and 179 tool calls and no review. Both ignored the advisory budget of ~40 reads. argon-medium read 110 distinct files 163 times (`app/models/jobpost.py` 15 times, mongoengine's `fields.py` from the uv cache 6 times). Their pace collapses as context grows: argon-medium reached call 80 at 151s, 100 at 234s and 150 at 606s. Peers finish with fewer calls (successful runs to date: composer-2.5 median 52, max 127; gpt-5.6-sol-high median 69, max 162). A cap of 80 interrupts argon at about 2–2.5 minutes, then resumes the same chat to write the review, which leaves it most of the 15 minutes.

## after output

One finding in the expected shape (the content is illustrative only):

### IMPORTANT: Retry loop hides the final timeout
**Location:** `src/jobs/sync.py:88`
**Current code:**
```python
for attempt in range(3):
    try:
        return sync()
    except TimeoutError:
        continue
```
**Suggested fix:**
```python
for attempt in range(3):
    try:
        return sync()
    except TimeoutError:
        if attempt == 2:
            raise
```
**Why:** after the third timeout the loop ends and the function returns `None`, so callers treat a failed sync as a success.

## before task

Based on the review criteria and project context above, here is your task.

## after task

Report every finding with the full detail the output section asks for, even when that makes the review long.
