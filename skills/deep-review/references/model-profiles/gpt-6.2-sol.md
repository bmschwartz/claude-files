---
key: gpt-6.2-sol
verified_against: gpt-6.2-sol-high
checked: 2026-12-14
sources:
  - https://developers.openai.com/api/docs/models/gpt-6.2-sol
  - https://developers.openai.com/api/docs/guides/prompt-engineering
---

## Rationale

- Baseline: no `order`, no inserts. OpenAI publishes nothing about prompt content for GPT-6.2 or for the Sol tier. `https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-6p2` returns 404, there is no `prompt-guidance-gpt-6p2` equivalent of the GPT-5.6 family guide, and the Sol model page carries positioning only ("Our go-to model for everyday work, from coding to powering agents at scale"), with no prompting guidance. Per [README](README.md) step 3, the baseline stays until the vendor publishes something or this repo's telemetry supports a change.
- No output-length insert, and this is measured, not assumed. On 2026-12-14 a side-by-side round on one diff (sha `7c9d8548`, `sc-5048--v1-agent-store-chat-turns`, two instances each, baseline prompt, no insert) gave `gpt-6.2-sol-high` 19,685 and 22,534 bytes against `gpt-5.6-sol-high`'s 10,558 and 7,076 and `composer-2.5`'s 12,140 and 9,634. Across all rounds in this repo the medians are 21,109 for 6.2-sol (n=4), 8,705 for 5.6-sol (n=33) and 10,085 for composer-2.5 (n=41). 6.2-sol is the longest external reviewer here, not the shortest, so 5.6-sol's terseness insert was added on 2026-12-14 and reverted the same day once this telemetry was found. Do not re-add it without new evidence.
- `gpt-5.6-sol`'s `order` (stop rules last) was NOT carried over either: it came from the GPT-5.6 family prompting guide, which is scoped to that family, and a version bump is a new key precisely so that guidance is not reused silently.
- `https://developers.openai.com/api/docs/guides/latest-model` ("Using GPT-6.3") is scoped to GPT-6.3 Astra and names GPT-6.2 only in its migration step. It says nothing about section order, repetition, absolutes or output length, so it would not justify a change here even if it applied.
- The one family-level page that names GPT-6.x models is the prompt-engineering guide, which orders a developer message Identity, Instructions, Examples, Context and says context is "usually best positioned near the end of your prompt". That would move `context` after `dimensions` and `severities`, but the same sentence hedges that "the exact optimal content and order may vary by which model you are using", and the guide's examples are GPT-6.3 Astra. One hedged sentence is not enough to reorder a prompt whose section order the synthesizer compares across reviewers; left at baseline until a run shows a reason.
- No `budget_scale`: the global `timeout_seconds: 900` applies and no run has come near it.
- Context: OpenAI's model page says 1,050,000 tokens with a 922,000-token maximum input, but Cursor reports this model as `GPT-6.2 Sol 272K High` in `_external-results.json` telemetry, the same 272K it reports for 5.6-sol. Treat 272K as the effective window on this harness. Either way the read budget is not constrained relative to `gpt-5.6-sol`. Reasoning effort `none` is rejected by the API for Sol; the default slug is `-high`, so this does not bite.
- No `tool_call_limit`: in the 2026-12-14 round 6.2-sol made 59 and 83 tool calls in 177s and 224s, more exploration than 5.6-sol's 45 and 45 but finishing well inside the 900s timeout. Revisit only if a run approaches the timeout.
