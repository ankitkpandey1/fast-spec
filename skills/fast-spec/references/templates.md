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

Web research: <yes | no, reason>

### N-001 <one-sentence finding>
Source: <path:line, a URL, or "user, <where>">
Kind: <code | web | user>
<One to four sentences: what was found and why it matters for the idea.>

## Holes

### H-001 <the hole in one sentence>
Phase: <product | design>
Raised by: <recon | answer to H-00n | dry run | contradiction>
Tried: code: <files or search terms | none, reason>; web: <query or URL | none, reason>
Closed by: <note N-00n | user, "their words" | assumed, call. If wrong: what breaks.>
````

Kind is exactly one of `code`, `web`, `user`. A `user` note quotes the user.

Hole rules:
- A hole is a point where the idea is silent or contradicts itself, the code or an earlier
  answer, and a different answer would change what is built or how it is checked.
- `Tried` always has both parts, each followed by text, on one line or continued on indented
  lines. Fill it before the hole goes to the user.
- `Closed by` starts with `note`, `user` or `assumed`. `assumed` always carries `If wrong:`.
- If the run has no holes, the `## Holes` section holds the single word `None`.
- Do not edit a closed hole in a later run. New holes get the next free id.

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
- <A call made without asking, with the reason. After an early stop: the call, then "If wrong: what breaks.">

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

## Dry-run prompt

Give the fresh agent only `product.md` and `design.md`, and this text:

```text
Outline the checker you would build from these files. List everything you had to guess: only
points where a different reading would change the checker or the build and the two files give no
way to choose. Statements under Assumptions are decided, do not list them. If there are none,
reply with the two words: No guesses
```

The dry run has passed when the reply is "No guesses".
