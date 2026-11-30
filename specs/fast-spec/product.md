# Product spec: fast-spec

## Problem
A person with an idea gives it to a coding agent in a few lines. The agent guesses the rest, and
the guesses surface as wrong code. Existing spec tools either ask a fixed number of questions
(N-005), ask nothing (N-008), or write specs that are too heavy for small work (N-008). None of
them ties each recommendation to saved evidence or shapes the spec so a checker can be built from
it. The first version of fast-spec fixed its question count by a size table (N-003), which the
user rejected (N-002).

## Users
- A developer or product owner who has an idea and wants a spec an agent can build from.
- A coding agent that builds from the spec.
- A person or agent that builds a checker from the spec, without talking to the author.

## Goals
- The user answers only questions that matter, each in under a minute, with the context in front
  of them.
- A builder who reads only the spec builds what the user meant.
- A reader can see how the spec was reached: what the user said, what the run did, and what it
  found (N-016).
- A checker can be written from the spec alone.
- The effort of a run follows the idea: a one-line idea costs minutes, a large one costs more.

## Non-goals
- It does not write product code or tests.
- It does not plan tasks, assign work or drive the build.
- It does not review a spec or plan that already exists.
- It does not depend on any other skill, service or tool (N-010).
- It does not keep the spec in step with the code after the build.

## Requirements

### R-001 Recon before questions
When a run starts, fast-spec reads the code the idea touches and saves each finding as a numbered
note with its source, before it asks the user anything.

### R-002 Idea check
Before the first question, fast-spec prints one line starting `Idea check:` that says one of
three things: the idea already exists in the code (with the file), it rests on an assumption a
note contradicts (with the note id), or neither was found.

### R-003 Hole list shown first
After recon, fast-spec lists every hole: a point where the idea is silent or contradicts itself,
the code or an earlier answer, and where a different answer would change what is built or how it
is checked. Before the first question it shows the user the title of each hole that needs them and a count
line with the totals.

### R-004 Holes decide the number of questions
fast-spec has no fixed number of questions. A hole raised by an answer is added to the list, and
the interview ends when every hole is closed.

### R-005 No question the notes can answer
When a note answers a hole, fast-spec states the answer as its own call with the note id and
does not ask the user.

### R-006 One question shape
Every question shows, in this order: the problem with the notes it rests on, the question, how to
decide, the options with what follows from each, and a recommendation. A recommendation is always
given and says whether it rests on notes or on judgment (N-001).

### R-007 Product spec first, approved by the user
fast-spec writes `product.md` with intent only, shows a short summary, and waits for the user's
approval before any design question. The one exception is R-017.

### R-008 Design spec with a named check per requirement
fast-spec writes `design.md` in which every requirement in `product.md` is covered by at least
one check that states its setup, action and expected observable result.

### R-009 Spec length follows the idea
The spec has no cap on requirements or decisions and no minimum. A section with nothing to say
holds the single word `None`.

### R-010 Recon depth follows the idea
fast-spec searches the web only when the idea depends on an outside fact. When it does not
search, `sources/notes.md` says so in one line with the reason.

### R-011 Holes are closed by code, then web, then the user
For every hole, fast-spec first looks for the answer in the code, then on the web when an outside
fact could settle it, and asks the user only when both fail. This order also applies to holes
found late, including guesses found by the checker dry run.

### R-012 Every hole records what was tried
`sources/notes.md` holds every hole with what was searched in the code, what was searched on the web or
why no outside fact applies, and how it was closed. The lint fails if a hole was put to the user
or assumed without that record.

### R-013 One gate for every run
A run finishes only when the lint passes, a fresh agent given only the two spec files reports
nothing it had to guess, and Open questions is `None` in both files. A small idea passes this in
one round because it has few holes.

### R-014 Early stop keeps the guesses visible
When the user says to stop asking while holes remain, fast-spec writes the spec, records each
remaining hole as an assumption that says what breaks if it is wrong, and lists those
assumptions in the hand-off.

### R-015 Hand-off and stop
At the end, fast-spec prints the paths of the two spec files and the sources folder and a short
summary, and does not
start coding.

### R-016 Plain files, no dependencies
The output is markdown files a person can read without fast-spec installed. The skill runs
with no other skill, service or package beyond Python for the lint.

### R-017 Few holes, one interview
When all holes that need the user fit in one question round of the host, fast-spec asks the
product and design questions together and asks for approval of both files at the end. Otherwise
it asks product questions first and gets approval of `product.md` before design questions.

### R-018 Contradictions are shown to the user
When an answer contradicts a note or an earlier answer, fast-spec records it as a hole that names
both sides and asks the user which one holds.

### R-019 A second run continues the first
When `specs/<slug>/` already exists, fast-spec reads it, leaves closed holes as they are, and
asks only about holes that are open or new. A hole closed as assumed after an early stop counts
as open.

### R-020 The agent decides only what is cheap to undo
When code and web cannot close a hole and a wrong call would be cheap to undo, fast-spec closes
it with its own call, records what breaks if the call is wrong, and lists it in the hand-off.
Every other such hole goes to the user.

### R-021 Every user input is kept word for word
The output folder has a `sources/` folder beside the spec. Its file `inputs.md` holds every
message the user gave during the run, starting with the idea, in order and exactly as typed. A
hole closed by the user quotes words that are in that file.

### R-022 The trajectory of the run is kept
`sources/trajectory.md` holds one entry for each step of the run, in order: what fast-spec did
and what came out. Every question is kept whole, as the user saw it: problem, question, how to
decide, options and recommendation. A finished run has entries for recon, the lint and the dry
run. The notes are in
the same folder.

## Assumptions
- The first host is Claude Code. Other agent hosts get plain-text questions. Reason: the skill
  already says so and the user did not object.
- The repository of the skill has no test suite or CI (N-012). Checks are run by hand or by an
  agent.

## Decisions log
- What decides the number of questions: the user chose "Open doubts decide" (N-002, N-004, N-007)
- What else adapts: the user chose all four, "Spec length, Recon and research depth, Number of
  interviews, Gate strictness" (N-002, N-008)
- A label for small ideas: the user chose "No label, holes drive it" (N-013)
- New doubts during the interview: the user said "that's point of interview, clear doubts (if
  more doubts that means either condadiction or more holes), either way spec should help user to
  close holes, that's whole point" (N-013)
- Small holes the agent may close itself: the user chose "Yes, if cheap to undo" (N-015)
- Keeping the inputs and the path of the run: the user said "it must track trajectory so we have
  output spec and sources (which has all inputs from users, tracjector and notes)" (N-016)
- How much of each question is kept: the user chose "Save full questions too" (N-017)
- Guesses found by the dry run: the user said "this can be more intelligent, check code, check
  web, if they cant close it then only ask. this also means what if it doesnt do code recon or
  check web?" (N-014)
- Stopping early: the user chose "Finish with marked guesses" (N-002)
- General use: the user said "it is general not tied up with my work or anywork, spec is plain
  document with full details so anyone can build or use" (N-010)

## Open questions
None
