# Templates

Read this before you write `notes.md`, `product.md` or `design.md`. The lint checks these
shapes. Text in angle brackets is a slot: replace it and remove the brackets.

Format rules:
- An id is a `###` heading that starts with the id: `### N-001 <title>`. The id is three or more
  digits. Number from 001 and do not reuse an id.
- A field is a line `Name: value`. A list marker (`- Name: value`) also works. A value may
  continue on following lines if they are indented.
- Section headings are `##`, spelled as below, in the order below.
- A fenced code block is not checked for placeholders or ids.
- Open questions holds exactly the word `None` when the spec is finished.

## notes.md

````markdown
# Notes: <slug>

Idea (user's words): "<the idea, quoted>"

### N-001 <one-sentence finding>
Source: <path:line, a URL, or "user, <where>">
Kind: <code | web | user>
<One to four sentences: what was found and why it matters for the idea.>
````

Kind is exactly one of `code`, `web`, `user`. A `user` note quotes the user.

## product.md

````markdown
# Product spec: <slug>

## Problem
<Who has what problem today. Two to five sentences. Cite notes: (N-001).>

## Users
- <Who uses this and what they need.>

## Goals
- <An outcome, not a feature.>

## Non-goals
- <Something a reader might expect, that this will not do.>

## Requirements

### R-001 <short title>
<One observable behaviour in one or two sentences. Prefer "When <event>, the system <response>".>

## Assumptions
- <A call made without asking, with the reason.>

## Decisions log
- <Question in a few words>: the user said "<their words>" (N-00x)

## Open questions
None
````

A requirement says what a person or a test can see. It does not say how it is built.

## design.md

````markdown
# Design spec: <slug>

## Approach
<The chosen approach in a short paragraph. Cite notes.>

## Decisions

### D-001 <decision title>
Chosen: <what we do, exact enough to build>
Rejected: <each other option and why not>
Evidence: <note ids, or a quote from the user>
Revisit when: <the fact that would reopen this>

## Interfaces

```<language>
<exact names, parameters, return types, formats, status codes, config keys>
```

## Edge cases
- <Input or state, and the exact behaviour.>

## Checks

### C-001 <what is checked>
Covers: <R-001, R-002>
Kind: <test | property | manual>
Setup: <state and data before the action>
Action: <what is done>
Expected: <what can be observed afterwards, with exact values>

## Build order
1. <A step, with the check ids that prove it.>

## Open questions
None
````

Check rules:
- Every requirement is covered by at least one check.
- `test` is an example-based automated test. `property` holds for generated inputs. `manual` is
  looked at by a person: Action says who looks at what.
- Expected is an observable result a wrong build would get wrong. "Works correctly" is not one.
- `Rejected` lists real alternatives. If no other answer is defensible, there is no decision to
  record: put the fact under Approach or Edge cases.
