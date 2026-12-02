---
key: grok-4.7
verified_against: grok-4.7-high
checked: 2026-09-29
tool_call_limit: 60
sources:
  - https://docs.x.ai/developers/grok-4-7
  - https://docs.x.ai/developers/model-capabilities/text/reasoning
  - https://x.ai/news/grok-4-7
---

## Rationale

xAI publishes no prompt-content guidance for Grok 4.7: its model and reasoning pages cover only API settings such as reasoning effort and caching. So this profile deliberately uses the shared baseline in its default order.

The launch post says the model checks its own work more carefully and works longer on hard tasks. Its predecessor, `cursor-grok-4.6-high`, was dropped for timeouts, and Grok 4.7 timed out in all 4 of its runs: twice as `grok-4.7-high-fast`, then as `grok-4.7-high` on 2026-09-29, at 480s after 77 tool calls and at 720s after 106. The prompt told it to plan on about 30 reads, and it never began writing. It was dropped from the defaults on 2026-09-30. A `budget_scale` alone is unlikely to help, because it ignored the read budget.

`tool_call_limit: 60` was added on 2026-10-29 for a trial with `--models`; it is still not a default. Grok's problem is pace, not rereading: in the two `grok-4.7-high` logs (`sc-3723--additional-timecard-docs/20260929-221620-vs-master`) it read 34 and 37 distinct files out of 44 and 54 reads, but took about 6s per call, reaching call 40 at 221s and 252s, call 60 at 358s and 385s, and call 80 at 479s. Argon's cap of 80 would leave Grok only about 7 minutes of the 900s timeout to write. At 60 it is interrupted at about 6–6.5 minutes, leaving over 8 minutes, close to the peers' medians (composer-2.5 52, gpt-5.6-sol-high 69). Promote it only if capped runs finish inside the timeout and the synthesizer's agreement analysis shows findings the other reviewers missed.
