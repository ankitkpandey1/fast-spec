# Templates

Read this before you write any file. The folder is `specs/<slug>/` with `product.md`,
`design.md` and `sources/` (`inputs.md`, `trajectory.md`, `notes.md`). The lint checks these
shapes. Text in angle brackets is a slot: replace it and remove the brackets.

`specs/` sits at the root of the target repository. Run the lint from that root:
`python3 <skill-dir>/scripts/spec_lint.py specs/<slug>`. After an early stop no approval is asked,
also not when the gate changes a requirement.

Format rules:
- An id is a `###` heading that starts with the id: `### N-001 <title>`. The id is three or more
  digits. Number from 001 and do not reuse an id.
- A field is a line `Name: value`. A list marker (`- Name: value`) also works. A value may
  continue on following lines if they are indented.
- Section headings are `##`, spelled as below, in the order below.
- A fenced code block is not checked for placeholders or ids.
- Open questions holds exactly the word `None` when the spec is finished.

## sources/inputs.md

One entry per message from the user, in order. The idea is `U-001`. Copy the words exactly as
typed, mistakes included. A chosen option is recorded with its label. Never edit an entry.

````markdown
# Inputs: <slug>

### U-001 The idea
In reply to: start
> <the user's words, on one or more lines that each start with "> ">

### U-002 <what the message is, in a few words>
In reply to: <the question or summary it answers>
> <the user's words>
````

## sources/trajectory.md

One entry per step, appended when the step ends. Never edit an entry. A finished run has at
least one entry each with Step `recon`, `lint` and `dry run`; `spec_lint.py --final` checks it.

````markdown
# Trajectory: <slug>

### T-001 <what happened, in a few words>
Step: <recon | holes | question | answer | write | approval | lint | dry run | hand-off>
Did: <files read, searches made, questions asked, files written>
Result: <note ids, hole ids, input ids, the lint output, or the dry-run reply>

### T-002 <the question in a few words>
Step: question
Did: Asked the user to close H-00n.
Problem: <the problem part, as shown to the user>
Question: <the question, as shown>
How to decide: <as shown>
Options:
  1. <option, as shown, with what follows from it>
  2. <option>
Recommendation: <as shown>
Result: asked
````

A `question` entry holds exactly one question and all five parts, word for word as the user saw
them. Write it when you ask, before the answer comes, and do not go back to it: the `answer`
entry that follows names the question's `T` id and the `U` id of the reply. An approval request
may carry the same parts but does not have to. Write an `approval` entry after the user's reply;
its Result names the `U` id.

## sources/notes.md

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
Closed by: <note N-00n | user, "their words" | agent, call. If wrong: what breaks. | assumed, call. If wrong: what breaks.>
````

Kind is exactly one of `code`, `web`, `user`. A `user` note quotes the user.

Hole rules:
- A hole is a point where the idea is silent or contradicts itself, the code or an earlier
  answer, and a different answer would change what is built or how it is checked.
- `Tried` always has both parts, each followed by text, on one line or continued on indented
  lines. Fill it before the hole goes to the user.
- `Closed by` starts with `note`, `user`, `agent` or `assumed`. The words after `user,` are
  copied from `inputs.md`; the lint checks that they are there. `agent` is the agent's own call
  on a hole that is cheap to undo. `assumed` is used only after the user stops early. Both always
  carry `If wrong:`.
- A hole that is listed but not yet closed has `Closed by: open`. Replace `open` when the hole
  is closed; that is not an edit of a closed hole. The lint rejects `open`, so none may be left
  at the gate.
- An `agent` call is written into the spec as a requirement, a decision or an edge case, not
  under Assumptions. Assumptions holds calls that had no hole and, after an early stop, the
  assumed holes.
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

The id at the end of a Decisions log line is a note the question rested on, or a `user` note
that quotes the answer. One `user` note may hold several answers.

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
