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

Change: <feature | migration | removal>

### N-001 <one-sentence finding>
Source: <path:line, a URL, or "user, <where>">
Kind: <code | web | user>
Quote: <for a code note: a line copied from Source, or "none, <reason>">
<One to four sentences: what was found and why it matters for the idea.>

## Holes

### H-001 <the hole in one sentence>
Phase: <product | design>
Raised by: <recon | answer to H-00n | dry run | contradiction>
Tried: code: <files or search terms | none, reason>; web: <query or URL | none, reason>
Closed by: <note N-00n | user, "their words" | agent, call. If wrong: what breaks. | assumed, call. If wrong: what breaks.>
````

Kind is exactly one of `code`, `web`, `user`. A `user` note quotes the user.

`Change` says what kind of idea this is. `migration` moves data, a schema, a service or a
deploy from one state to another while it runs. `removal` deletes or retires code, a service, a
task or a setting. Anything else is `feature`. For `migration` and `removal`, read
`references/migrations.md`: the lint then requires an inventory note and a `rollout` check.

A `code` note carries `Quote:`, a line copied from the cited file. `spec_lint.py --verify-code`,
run from the repository root, opens each Source in the working tree and checks that its Quote is
within 3 lines of the cited line. An empty Quote fails. Use `Quote: none, <reason>` only when
the note cites no line, as for an empty repository, or cites a file in another repository or at
an older commit.

A code note that says how a name is used cites the line that consumes the name, not only the
line that defines it. A registry may key on a class name, not on the string you expect.

Hole rules:
- A hole is a point where the idea is silent or contradicts itself, the code or an earlier
  answer, and a different answer would change what is built or how it is checked.
- `Tried` always has both parts, each followed by text, on one line or continued on indented
  lines. Fill it before the hole goes to the user. A host with no web access writes
  `web: none, host has no web access`. A contradiction hole writes
  `web: none, a contradiction is not an outside fact`.
- `Closed by` starts with `note`, `user`, `agent` or `assumed`. The words after `user,` are
  copied from `inputs.md`; the lint checks that they are there and not empty. `agent` is the agent's own call
  on a hole that is cheap to undo. `assumed` is used only after the user stops early. Both always
  carry `If wrong:`.
- A hole with `Raised by: contradiction` is closed only by `user`, or by `assumed` after an
  early stop. A contradiction found at recon also has `Raised by: contradiction`. A call that weakens a goal the user stated is a contradiction, also when the agent
  makes it.
- A hole that is listed but not yet closed has `Closed by: open`. Replace `open` when the hole
  is closed; that is not an edit of a closed hole. The lint rejects `open`, so none may be left
  at the gate.
- An `agent` call is written into the spec as a requirement, a decision or an edge case, not
  under Assumptions. Every call the agent makes is a hole first. Assumptions holds only the
  holes closed as `assumed`, each naming its hole id, and every product hole closed as
  `assumed` is listed there; the lint checks both. Before an early stop
  it holds `None`.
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
- <An outcome, not a feature.> (R-001, R-002)

## Non-goals
- <Something a reader might expect, that this will not do.>

## Requirements

### R-001 <short title>
<One observable behaviour in one or two sentences. Prefer "When <event>, the system <response>".>

## Assumptions
- <After an early stop only: the call, then "If wrong: what breaks." (H-00n)> Otherwise: None

## Decisions log
- <Question in a few words>: the user said "<their words>" (N-00x)

## Open questions
None
````

A requirement says what a person or a test can see. It does not say how it is built.

Each goal ends with the requirements that serve it. Every goal the user stated in `U-001`, such
as speed, safety, no downtime or no data loss, is a goal here or a non-goal with the user's
words. It is never dropped and never weakened without the user.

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
Precedent: <path:line where this codebase already does the same kind of thing | none, <what was searched>>
Precedent quote: <for a path:line Precedent: the cited line, copied | none, <reason>>
Revisit when: <the fact that would reopen this>

## Interfaces

```<language>
<exact names, parameters, return types, formats, status codes, config keys>
```

How it runs: <for each interface: how this codebase calls it, what it returns or raises on failure, and, if it writes, who commits>

## Edge cases
- <Input or state, and the exact behaviour.>

## Checks

Runs in: <where the checks run, the rights they have there, and the state they share | none, <reason>>

### C-001 <what is checked>
Covers: <R-001, R-002>
Kind: <test | property | manual | rollout>
Setup: <state and data before the action>
Action: <what is done>
Expected: <what can be observed afterwards, with exact values>
Fails if: <the wrong build that makes Expected false>

## Build order
1. <A step, with the check ids that prove it.>

## Open questions
None
````

Interface rules:
- Name each interface the way the code that calls it will name it. Exact names come from a note.
- Every config key, environment variable or secret the design reads says where it is set in
  each environment, or names the build order step that adds it and who does that step.
- A decision that refuses an action lists, under Edge cases, every call path that reaches it,
  default arguments included.

Check rules:
- Every requirement is covered by at least one check.
- `test` is an example-based automated test. `property` holds for generated inputs. `manual` is
  looked at by a person: Action says who looks at what. `rollout` runs the release steps in
  production order on a real server; see `references/migrations.md`.
- Expected is an observable result a wrong build would get wrong. "Works correctly" is not one.
- `Fails if` names a wrong build that this check catches. If you cannot name one, the check
  proves nothing.
- `Runs in` says where the checks run: the test command, the rights it has (for example, can
  it create a database), and the state tests share. Each Setup must be buildable there.
- A requirement that something does not change gets a `manual` check where a person reads the
  diff. A test passes with or without the change.
- `Precedent` starts with a `path:line` or with `none, ` and what was searched. The lint
  rejects any other start, such as `probably`. A decision does not cite its own build as its
  precedent.
- A `path:line` Precedent has a `Precedent quote:` line copied from the cited line.
  `--verify-code` checks it the way it checks a code note's Quote. Write `at commit <sha>` right
  after the `path:line` when it cites an older commit: the quote must then be there but is not
  checked. Write `Precedent quote: none, <reason>` for a file in another repository.
- `Rejected` lists real alternatives. If no other answer is defensible, there is no decision to
  record: put the fact under Approach or Edge cases.

## Dry-run prompt

Give the fresh agent only the paths of `product.md` and `design.md`, and this text. Its first
line, with the two paths filled in, keeps the agent from reading anything else.

```text
Read only these two files and nothing else (no other files, no repository, no web):
<path of product.md>
<path of design.md>

Outline the checker you would build from these files. List everything you had to guess: only
points where a different reading would change the checker or the build and the two files give no
way to choose. These also count as guesses: an interface that does not say how it is called,
what it returns on failure, or, if it writes, who commits; a config key that does not say where
it is set, or, if a build order step adds it, who does that step; a check whose Setup needs a
right or a state that the Runs in line does not give, or that the wrong build in its Fails if
line would still pass. Statements under Assumptions are decided, do not list them.
If there are none, reply with the two words: No guesses
```

A round has passed when the reply is "No guesses", ignoring outer white space and a final
period; any other reply is a list of guesses. The dry run ends then, or after round 4. An agent
that fails or times out is not a round: start a new one. The hand-off says whether the dry run
ended at round 4 and names the round-3 and round-4 guesses the user closed.

## Review prompt

Give a fresh agent the paths of `product.md`, `design.md` and `sources/`, and this text. It runs
once, after the dry run ends.

```text
Read the spec and its sources. List each place where the spec contradicts itself, a note or the
user's words in inputs.md; each goal stated in the idea and each closed hole whose answer the
spec does not carry; and the strongest way the design could fail its goals. Name the file and
line on each side. If there are none, reply with the two words: No findings
```

Each finding is a hole with `Raised by: dry run`, closed in the usual order. A finding that the
spec weakens a goal the user stated has `Raised by: contradiction`. Record the review as a
trajectory entry with `Step: dry run`.
