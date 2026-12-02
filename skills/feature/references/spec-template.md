# <Feature>: spec

**Drafted:** <YYYY-MM-DD>. **Tier:** <tier>. **Status:** <draft | approved YYYY-MM-DD>

**Sources:** <ticket, PRD, sibling specs in other repos, with paths>

## Why

<Two to five bullets: the problem, who has it, and what changes for them.>

## Decisions

- <decision>. <reason>. (<user>, <YYYY-MM-DD>)

## Claims checked against the code

| Claim | Verdict |
| --- | --- |
| <assumption> | **Yes/No/Mostly/Probably not.** <evidence with `file:line` or numbers> |

## Contract

<Request and response models, or the data shape, with every field's type, optionality and source. Mark each field whose source can be missing or dangle. Statuses returned, and errors with their codes.>

## Rules every ticket follows

- <Project rules this feature must honour, named by their CLAUDE.md section, plus anything feature-specific: limits as constants, naming prefixes, what is never caught.>

## Work breakdown

### Ticket 1: <title> (~<n> lines including tests, tier <tier>)
- **Ships alone:** <what works in production once this merges, with no later ticket>
- **Needs:** <tickets, or none>
- **Files:** `<path>`, mirrors `<path>` (created <YYYY-MM-DD>)
- **Tests:** <test>, which fails if <the wrong implementation it catches>
- **Deploy:** <numbered steps, each naming its environment and command, or none>

## Open questions

- <Question, owner, what blocks on it.>
