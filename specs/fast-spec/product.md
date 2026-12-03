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
  of them. (R-001, R-002, R-003, R-004, R-005, R-006, R-011, R-020)
- A builder who reads only the spec builds what the user meant. (R-007, R-008, R-014, R-018,
  R-023, R-024, R-026, R-028)
- A reader can see how the spec was reached: what the user said, what the run did, and what it
  found (N-016). (R-012, R-015, R-016, R-019, R-021, R-022)
- A checker can be written from the spec alone. (R-008, R-013, R-027)
- The effort of a run follows the idea: a one-line idea costs minutes, a large one costs more.
  (R-009, R-010, R-017)
- A spec that passes the gate does not hand the build a dropped goal, a stale code fact, a missed
  caller or repository, or an untried release order (N-018). (R-025, R-029, R-030, R-031, R-032,
  R-033)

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
decide, the options with what follows from each, and a recommendation, in plain technical English
(N-052). A recommendation is always given and says whether it rests on notes or on judgment
(N-001).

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
A run finishes only when the lint passes, Open questions is `None` in both files, the dry run
has ended, the review of R-033 is done and one last dry run has read the final files. In the dry
run a fresh agent given only the two spec files lists what it had to guess; it ends when a round
reports no guess or when round 4 is done. Guesses from rounds 3 and 4 and from the last dry run
that code and web cannot close go to the user, not to an agent call (N-053).
A small idea passes in one round because it has few holes.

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

### R-023 Every goal names its requirements
Each bullet under Goals ends with the ids of the requirements that serve it. Each goal stated in
the idea becomes a goal or a hole for the user.

### R-024 No call weakens a goal without the user
Assumptions holds only holes closed as assumed after an early stop, each naming its hole. A call
that would weaken a stated goal is a contradiction hole, and only the user closes it.

### R-025 Code facts can be checked again
Each code note copies the line it cites into a `Quote:` line, or says `none` with a reason. A
lint option reports every quote that is no longer within 3 lines of its cited line. A note on
how a name is used cites the line that consumes it (N-049).

### R-026 Interfaces say how they run
Each interface in `design.md` says how the code calls it, what it returns or raises on failure,
and, if it writes, who commits. Each config key it reads says where it is set in each
environment, or names the build order step that adds it and who does that step (N-059). A
decision that refuses an action lists every call path that reaches it, default arguments
included (N-050).

### R-027 Every check can be set up and can fail
`design.md` says where its checks run, with the rights and shared state there, and each check
names the wrong build it catches. This holds for every spec, small ones too. A requirement that
something does not change has a manual check where a person reads the diff (N-051).

### R-028 Every decision names its precedent
Each decision names where the codebase already does the same kind of thing, or says that nothing
was found and what was searched. When it names a line, it copies that line, and the lint option
of R-025 reports a copy that is no longer within 3 lines of it (N-054).

### R-029 The kind of change is stated
`sources/notes.md` says whether the idea is a feature, a migration or a removal.

### R-030 A migration or removal has a full inventory
For a migration or a removal, every repository that builds, deploys, configures or calls the
thing is searched by a command, and each hit is assigned to a build order step or kept with a
reason.

### R-031 A migration or removal has a rollout check
For a migration or a removal, at least one check runs the release steps in production order on a
real server, with a probe that would see what the goals rule out.

### R-032 Specs from an earlier version fail until brought up to date
The lint, run as the gate runs it with the quote check, fails a spec written by version 0.3.0
and names each missing line. A second run of
fast-spec on that folder adds them.

### R-033 A review reads the spec with its sources
After the dry run, a fresh agent reads the spec and its sources and lists contradictions between
them, goals or holes the spec drops, and the strongest attack on the design. Each finding becomes
a hole closed in the usual order.

## Assumptions
None

## Decisions log
- What decides the number of questions: the user chose "Open doubts decide" (N-002, N-004, N-007)
- What else adapts: the user chose all four, "Spec length, Recon and research depth, Number of
  interviews, Gate strictness" (N-002, N-008). A later answer, "No label, holes drive it", kept one
  gate for every run (N-013)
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
- Specs written by 0.3.0: the user chose "Yes, breaking change (Recommended)" (N-027)
- The new lines in small specs: the user chose "Always required (Recommended)" (N-027)
- A round limit for the dry run: the user chose "After 3 rounds, ask me (Recommended)" (N-027)
- A dry run after the answers at round 3: the user chose "One final dry run (Recommended)"
- Where the quote check runs: the user chose "Separate flag, gate runs it (Recommended)" (N-027)
- A review of consistency, completeness and attack: the user said "also self consistency check?"
  and "completetionless? adverisial review self reflection?", then chose "Both (Recommended)"
  (N-028)
- Manual checks, other repositories and a blind dry run, at round 3: the user chose "Yes, name
  the event (Recommended)", "Ask user + code names (Recommended)" and "Paths + read limit
  (Recommended)" (N-042)
- Fixes after the review: the user chose "One last blind dry run (Recommended)" (N-053)
- Guesses left at round 3 or 4: the user chose "Rounds of up to 4 (Recommended)" (N-053)
- Parts of issue 1 not built: the user chose "Build all three now" (N-053)
- How a Precedent is checked: the user chose "Quote line, like notes (Recommended)" (N-054)
- The round cap in the skill: the user chose "Yes, same gate text (Recommended)" (N-054)
- General use: the user said "it is general not tied up with my work or anywork, spec is plain
  document with full details so anyone can build or use" (N-010)

## Open questions
None
