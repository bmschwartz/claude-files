# Walkthrough: <ticket title>

**Branch:** `<branch>` · **Base:** `<base>` · **Diff:** <files changed, +added/−removed>

## Reading order

1. <Section name>: <one-line reason it comes here>

Sections are ordered riskiest first: data writes, queries and their projections, error paths, then the response shape, then wiring.

## <Section name>

**What and why:** <two or three sentences, citing the spec section or decision it implements.>

```<lang>
<the important lines only, from `path:line-range`>
```

**Watch for:** <the one thing in this section most likely to be wrong, and how the code handles it.>

**Pinned by:** `<test name>`, which fails if <the plausible wrong implementation>.

## Deviations from the spec

- <What changed, why, and the Decisions line that records it. Write "None." when nothing changed.>

## Not covered

- <Anything untested or deferred, and why. Write "None." when everything is covered.>

## PR description

<Title in the repo's commit style.>

<Three to six bullets: what changed and why, the deploy steps, anything a reviewer should look at first. Write it in the user's voice. No AI attribution.>
