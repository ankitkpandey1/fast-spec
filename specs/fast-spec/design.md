# Design spec: fast-spec

## Approach
fast-spec stays a skill: instructions in `SKILL.md`, formats in `references/`, and one stdlib
lint script. The size table (N-003) is removed. The output folder holds the spec (`product.md`,
`design.md`) and `sources/` (`inputs.md`, `trajectory.md`, `notes.md`). In this file `notes.md`
means `sources/notes.md`. One list of holes in `notes.md` drives the run:
recon fills it, code and web close what they can, the user closes the rest, and the gate reopens
it when a fresh agent has to guess (N-013, N-014). A small idea is short because it has few
holes, not because of a label. The lint makes the adaptive behaviour checkable by reading the
hole records.

Version 0.4.0 answers issue 1, a build from a spec that passed the 0.3.0 gate and still met nine
kinds of gap (N-018). The spec format gains lines the lint requires (N-019): requirement ids on
goals, an assumed hole behind each assumption, a precedent on each decision, a Runs in line, a
Fails if line on each check, a quote on each code note and a Change line. A migration or a
removal also reads `references/migrations.md` (N-021). The dry-run prompt names more kinds of
guess (N-023). The dry run stops after round 4 (D-005, N-055). Then a review reads the spec
with its sources, and one last blind dry run reads the final files (D-019, N-056). Claude Code is the tested host; a host with no question tool asks in plain text (N-026).

## Decisions

### D-001 Holes are recorded in notes.md
Chosen: `notes.md` gets a `## Holes` section after the notes. Each hole is a `### H-001` entry
with the fields Phase, Raised by, Tried and Closed by, in the shape given under Interfaces. When
a run has no holes the section holds the single word `None`.
Rejected: keeping the hole list only in the chat, because R-003, R-004, R-011 and R-012 could not
be checked afterwards. A separate `holes.md` file, because a fourth file adds reading for no gain.
Evidence: N-014, N-009
Precedent: skills/fast-spec/SKILL.md:51 at commit c4177c0, where findings were already numbered
  notes in `notes.md`; holes take the same form
Precedent quote: as a note `N-001`, `N-002`, ... in `notes.md` with its `Source:` (`path:line` or a URL) and
Revisit when: one run produces more than about 40 holes and `notes.md` becomes hard to read.

### D-002 Close order is code, then web, then the user
Chosen: for each hole the agent searches the code, then the web if an outside fact could settle
it, and writes what it searched in `Tried`. Every hole, however it is closed, has a `Tried` line with a `code:` part and a `web:` part, each
followed by text. A part is either what was searched or `none, <reason>`. One question closes
exactly one hole. If an answer is unclear, the follow-up is a new hole with
`Raised by: answer to H-00n`.
Rejected: asking the user first and checking later, because the user said to ask only when code
and web cannot close it. Trusting the agent with no record, because the user asked what happens
if it skips recon.
Evidence: N-014
Precedent: skills/fast-spec/SKILL.md:19 at commit c4177c0, "Read before you ask. No question if the
  notes can answer it."
Precedent quote: 1. Read before you ask. No question if the notes can answer it.
Revisit when: a host gives the lint a way to see real tool calls, so the record can be verified
and not only required.

### D-003 The hole count is shown before the first question
Chosen: before the first question the agent prints the title of each hole that needs the user,
one per line, then one count line in this form:
`Holes: <total>. Closed from code or web: <n>. My calls: <k>. Need you: <m>. Say "enough" at any time to stop.`
The line counts the holes listed at step 2, the ones the `holes` trajectory entry names: these
have `Raised by: recon`, or `Raised by: contradiction` for a contradiction found at recon.
`<total>` is their number, `<n>` is how many of those are closed by a note, `<k>` is how many are
closed by an agent call, and `<m>` is the rest. The
sentence about "enough" is always printed, also when `<m>` is 0.
Rejected: showing the count only in the hand-off, because the user could not judge the length of
the interview up front.
Evidence: the user chose "Open doubts decide", whose description said it shows the count up front
(N-002)
Precedent: skills/fast-spec/SKILL.md:37 at commit c4177c0, the size line printed before the first
  question, which the count line replaces
Precedent quote: **0. Size the idea.** Say small, medium or large and give one line of why. Size sets the question
Revisit when: users report the line as noise.

### D-004 One interview when the user's holes fit one question round
Chosen: after recon, take the `<m>` of the count line: the holes raised by recon that need the
user, product and design together. If `<m>` is no more than the number of questions the host's
question tool takes in one call, they are asked in one round and the user approves both files at
the end. That number is 4 in Claude Code (N-011) and 4 for a host with no question tool. Any other host
uses the number its question tool takes in one call, as that tool describes it (N-046). Otherwise the
product holes are asked first and `product.md` is approved before design holes are asked.
Rejected: a size label such as tiny, because the user chose "No label, holes drive it". Always
two interviews, because the user chose that the number of interviews adapts.
Evidence: N-013, N-011
Precedent: skills/fast-spec/SKILL.md:25 at commit c4177c0, "Batch independent questions, up to the
  host's limit"
Precedent quote: question. Batch independent questions, up to the host's limit. If the tool's fields are too
Revisit when: users approve combined specs that later turn out wrong in intent.

### D-005 Dry-run guesses become holes, and the dry run stops after round 4
Chosen: every guess the fresh agent reports is added as a hole with `Raised by: dry run`. It is
closed by code, then web, then the user, like any other hole. The dry run repeats with a new
fresh agent until a round reports no guess, and runs at most 4 rounds. Guesses from rounds 1 and
2 may also be closed by an agent call (D-009). Guesses from round 3 that code and web cannot
close go to the user in rounds of up to the host's limit (H-061); the spec is fixed, and round 4
runs. Guesses from round 4 go the same way, and then the dry run ends, whatever round 4 reported.
The hand-off says when the dry run ended at round 4 and which guesses the user closed. After an
early stop the dry run still runs: a guess that code and web cannot close is closed as assumed
and is not asked. A marked assumption is not a guess.
Rejected: no limit, as in 0.3.0, because rounds on the example kept finding new detail and the
first run of this spec took 11 rounds over three spec changes, each ending in "No guesses" (N-024); the user chose "After 3 rounds, ask me
(Recommended)". No dry run after the answers at round 3, because a fix made from them would never
be read by a fresh agent; the user chose "One final dry run (Recommended)". Letting the agent
close the guesses left at round 3 by its own call, because the user chose to be asked.
Evidence: N-014, N-024, N-027, N-053, N-055, the user chose "One final dry run (Recommended)"
Precedent: skills/fast-spec/SKILL.md:76 at commit c4177c0, which turned each dry-run guess into a fix
  or a question
Precedent quote: Fix each guess in the spec from the notes, or turn it into one more question to the user (it
Revisit when: runs often end at round 4 with guesses the user calls noise.

### D-006 A contradiction is a hole that always goes to the user
Chosen: when an answer contradicts a note or an earlier answer, the agent adds a hole with
`Raised by: contradiction` whose title names both sides. Its `Tried` line has the usual two parts: `code:` names the two sources that disagree, and `web:`
is `none, a contradiction is not an outside fact`. It is closed only by the user, never by assumption unless the user stopped early.
Rejected: letting the newest answer win silently, because the user may have misread the earlier
question and the spec would hide the conflict.
Evidence: N-013
Precedent: skills/fast-spec/SKILL.md:53 at commit c4177c0, the check that the idea rests on a wrong
  assumption
Precedent quote: ask for notes in that format. Check the idea too: say if it already exists in the code or rests
Revisit when: never observed in practice after 20 runs.

### D-007 Early stop closes holes as assumptions that state the damage
Chosen: when the user says to stop, each open hole gets `Closed by: assumed, <the call>. If
wrong: <what breaks>.` and the same sentence is copied under Assumptions in `product.md` (product
holes) or as a decision in `design.md` (design holes). A design hole becomes a full decision entry: Chosen is the call, Rejected is the other reading,
Evidence is `user stopped early, H-00n`, Precedent is what the code shows or
`none, user stopped early` (N-039), and Revisit when is `the user answers H-00n`. The
`If wrong:` clause appears word for word in both places. The hand-off lists them. After
an early stop no approval is asked: the files are written, the gate runs, and the hand-off
follows.
Rejected: refusing to finish, because the user chose "Finish with marked guesses".
Evidence: N-002
Precedent: skills/fast-spec/SKILL.md:46 at commit c4177c0, which stated leftover calls as
  assumptions when the budget was spent
Precedent quote: A small idea gives a short spec. The budget is a cap, not a target. When it is spent, state the
Revisit when: builders are found to ignore the marked assumptions.

### D-008 notes.md states whether the web was searched
Chosen: `notes.md` has a line `Web research: yes` or `Web research: no, <reason>` directly under
the idea line, which is the line that starts `Idea (user's words):`.
Rejected: inferring it from the presence of web notes, because a search that found nothing leaves
no note.
Evidence: N-014
Precedent: none, searched SKILL.md and templates.md at commit c4177c0 for a line that says whether
  the web was searched
Revisit when: the hole records alone prove sufficient.

### D-009 The agent closes a hole itself only when a wrong call is cheap to undo
Chosen: when code and web cannot close a hole, the agent may close it as
`Closed by: agent, <call>. If wrong: <what breaks>.` only if a builder could change the result in
minutes without touching anything the user asked for. In every other case, and when in doubt, it
asks the user. Agent calls are listed in the hand-off and are not asked again in a later run.
`assumed` is kept for holes left open by an early stop.
Rejected: always asking, because this run would have needed 24 questions for 7 that mattered.
Sending the small holes as one list to veto, because the user chose the agent's call.
Evidence: N-015
Precedent: skills/fast-spec/SKILL.md:22 at commit c4177c0, which let the agent state a call under
  Assumptions with no question
Precedent quote: Otherwise state the call under Assumptions (product) or in a decision (design).
Revisit when: a builder is found to have built on an agent call the user would have rejected.

### D-010 Sources are three append-only files beside the spec
Chosen: `specs/<slug>/sources/` holds `inputs.md` (every user message, word for word, as
`U-001`, `U-002`), `trajectory.md` (one `T-001` entry per step, written when the step ends) and
`notes.md` (findings and holes). `product.md` and `design.md` stay at the top of the folder. The
idea is `U-001`. A hole closed by the user quotes words that are in `inputs.md`, and the lint
checks that.
Rejected: one log file for everything, because inputs and findings are read for different
reasons and a checker needs the user's words apart. Saving the host's own session transcript,
because its format belongs to one host and it holds tool output the reader does not need (N-010).
Keeping `notes.md` beside the spec, because the user named the two groups: output spec and
sources. One short line per question in the trajectory, because the user chose "Save full
questions too" (N-017).
Evidence: N-016, N-017
Precedent: none, searched the skill folder at commit c4177c0 for a file other than `notes.md` that
  keeps what the run did
Revisit when: a run's trajectory passes about 100 entries and becomes hard to read.

### D-011 Goals cite requirements, and Assumptions holds only assumed holes
Chosen: each Goals bullet ends with the ids of the requirements that serve it, in parentheses.
Each goal stated in the idea becomes a goal or a hole. Assumptions holds `None` or bullets that
each name a hole closed as assumed. A call that weakens a stated goal is a contradiction hole,
and only the user closes it, or after an early stop it is closed as assumed.
Rejected: keeping "calls that had no hole" under Assumptions, as in 0.3.0, because that is how a
stated goal was weakened without the user in issue 1 (N-018, N-020). A check that every goal is
covered by some check, because the lint cannot tell whether a check serves a goal.
Evidence: N-018, N-020
Precedent: skills/fast-spec/references/templates.md:177 at commit ee04e87, where a check names
  the requirements it covers in its Covers line
Precedent quote: Covers: <R-001, R-002>
Revisit when: a goal with requirement ids is still missed by the build.

### D-012 Code notes quote their line, checked by a separate flag
Chosen: a code note has `Quote:`, a line copied from its Source, or `none, <reason>` when no line
is cited, the line is in another repository or at an old commit. `--verify-code` reads each
cited file from the folder the lint runs in and fails when the quote is not within 3 lines.
Plain lint and `--final` never read the code. The gate runs `--final --verify-code` from the
root of the target repository.
Rejected: making the check part of `--final`, because the example has no real code and a spec
must still lint after its code moves (N-022); the user chose "Separate flag, gate runs it
(Recommended)". Dropping it, because the dry run cannot see the code.
Evidence: N-022, N-027
Precedent: skills/fast-spec/scripts/spec_lint.py:360 at commit ee04e87, where SL028 checks a
  user's quote against `inputs.md`
Precedent quote: errors.append(Error(doc.path, closed.line if closed else hole.line, "SL028", hole.ident))
Revisit when: quotes break often on changes that do not touch the cited fact.

### D-013 Runs in and Fails if are required in every spec
Chosen: the Checks section has a `Runs in:` line before the first check, and every check has a
`Fails if:` line. Both are required whatever the size of the idea. `Runs in` may be
`none, <reason>`.
Rejected: Fails if only on test and property checks, because a manual check can also pass a wrong
build. Only for migrations and removals, because the gaps of issue 1 can hit a feature. The user
chose "Always required (Recommended)".
Evidence: N-018, N-027
Precedent: skills/fast-spec/references/templates.md:181 at commit ee04e87, where Expected must be
  something a wrong build gets wrong; Fails if names that build
Precedent quote: Expected: <what can be observed afterwards, with exact values>
Revisit when: small specs show Fails if lines that only restate Expected.

### D-014 Each decision names its precedent
Chosen: each decision has `Precedent:`, the path and line where the codebase already does the
same kind of thing, or `none, <what was searched>`. A decision does not cite its own build as its
precedent. A `path:line` Precedent has `Precedent quote:`, the cited line copied, or
`none, <reason>` for a file in another repository. `--verify-code` checks the quote as it checks
a code note's Quote (SL042). With `at commit <sha>` right after the path:line, the quote must be
there but is not compared (H-110). A missing quote fails only under `--verify-code` (H-109).
Rejected: leaving the house pattern to the reviewer, because a decision against it reached the
build in issue 1 (N-018). A check that only the file and line exist, because code that moved
within the file still passes; the user chose "Quote line, like notes (Recommended)".
Evidence: N-018, N-019, N-054, N-058
Precedent: none, searched SKILL.md and templates.md at commit ee04e87 for a rule that asks how
  the codebase already does a thing
Revisit when: most decisions in real runs say `none`.

### D-015 The kind of change is stated, and migrations read their own reference
Chosen: `notes.md` has `Change: feature`, `Change: migration` or `Change: removal` under the idea
line. For a migration or a removal the agent reads `references/migrations.md`: it searches every
repository that builds, deploys, configures or calls the thing, always asks the user which
other repositories do so and adds those the code names (N-042), writes an inventory note per
repository made by a command, assigns each hit, and writes at least one `rollout` check.
Rejected: the migration rules in `SKILL.md`, because a feature run does not need them and
`SKILL.md` holds only what every run needs. Guessing the kind from the idea, because a reader and
the lint need it stated.
Evidence: N-018, N-021, N-042
Precedent: skills/fast-spec/references/templates.md:76, the `Web research:` line, the other line
  under the idea line that states a fact about the run
Precedent quote: Web research: <yes | no, reason>
Revisit when: a run does not fit any of the three kinds.

### D-016 Specs written by 0.3.0 fail the 0.4.0 lint
Chosen: the new lines are errors, not warnings. `CHANGELOG.md` marks 0.4.0 as breaking. A second
run of fast-spec on an old folder adds the missing lines.
Rejected: warnings for one version, because a new spec that skips the new lines would also pass.
The user chose "Yes, breaking change (Recommended)".
Evidence: N-025, N-027
Precedent: none, searched CHANGELOG.md for an earlier entry marked breaking
Revisit when: someone outside this repository keeps 0.3.0 specs that must pass unchanged.

### D-017 The dry-run prompt names the guesses the lint cannot see
Chosen: the prompt counts as a guess an interface with no word on how it is called, what it
returns on failure or who commits; a config key with no source, or added by a build order step
that names nobody to do it (N-059); and a check whose Setup needs
what Runs in does not give, or that its Fails if build would still pass. The agent gets only the
paths of the two files, and the prompt's first line keeps it to them (N-042). The text is under
Interfaces.
Rejected: lint rules for these, because the lint cannot tell an interface or a config key from
other text in the Interfaces section.
Evidence: N-018, N-023, N-042
Precedent: skills/fast-spec/references/templates.md:205 at commit ee04e87, the 0.3.0 prompt this
  one extends
Precedent quote: way to choose. Statements under Assumptions are decided, do not list them. If there are none,
Revisit when: dry runs list these guesses as noise on specs with no interface.

### D-018 The tested host is named in the README, not assumed in the spec
Chosen: the spec states that Claude Code is the tested host as a fact from the README (N-026). A
host with no question tool asks in plain text and stops until the user answers.
Rejected: keeping it under Assumptions, because Assumptions now holds only assumed holes (D-011).
Evidence: N-026
Precedent: none, searched README.md and SKILL.md for another named host
Revisit when: a second host is tested.

### D-019 A review reads the spec with its sources after the dry run
Chosen: after the dry run ends, one fresh agent gets `product.md`, `design.md` and `sources/`
with the review prompt under Interfaces. It lists contradictions between the spec and its
sources, stated goals or holes the spec drops, and the strongest attack on the design. Each
finding is a hole with `Raised by: dry run`, closed in the usual order, except a finding that the
spec weakens a stated goal, which is a contradiction hole for the user (D-011). The review runs once; a
fix that changes a requirement is approved again. Then one last blind dry run, as in D-005, reads
the final files; a guess that code and web cannot close goes to the user (H-097). Then the final
lint runs. The review's trajectory entry has `Step: dry run`. The prompt is in
`references/templates.md` (N-057).
Rejected: only for this run, and only in the skill; the user chose "Both (Recommended)". No fresh
read after the review, as H-064 had it, because fixes from the review would be read by no fresh
agent; the user chose "One last blind dry run (Recommended)". A new
`review` value for Raised by and Step, because it needs a lint change and the checker gains
nothing from it. Giving the review to the blind dry-run agent, because a blind agent cannot see
the idea or the notes.
Evidence: N-018, N-028, N-053, N-056
Precedent: skills/fast-spec/SKILL.md:100 at commit ee04e87, the checker dry run, the other fresh
  agent in the gate
Precedent quote: - (b) Checker dry run. Give a fresh agent only `product.md` and `design.md` (a sub-agent if the
Revisit when: reviews in real runs find nothing the dry run did not.

## Interfaces

```text
notes.md, after the idea line:
Web research: yes
Web research: no, <reason>

notes.md, after the last note:
## Holes

### H-001 <the hole in one sentence>
Phase: product | design
Raised by: recon | answer to H-00n | dry run | contradiction
Tried: code: <files or search terms | none, reason>; web: <query or URL | none, reason>
Closed by: note N-00n | user, "<their words>" | agent, <call>. If wrong: <what breaks>.
           | open, only while the run is going; SL025 rejects it (N-065)
           | assumed, <call>. If wrong: <what breaks>.

sources/inputs.md, one entry per user message, in order, never edited afterwards:
### U-001 <what the message is, in a few words>
In reply to: start | <the question or summary it answers>
> <the user's words, exactly as typed, on one or more lines that start with "> ">

sources/trajectory.md, one entry per step, appended when the step ends, never edited afterwards:
### T-001 <what happened, in a few words>
Step: recon | holes | question | answer | write | approval | lint | dry run | hand-off
Did: <what the agent did: files read, searches made, questions asked, files written>
Result: <what came out: note ids, hole ids, input ids, lint output, the dry-run reply>
An entry with Step question holds exactly one question and five more fields, each with the text
the user saw: Problem, Question, How to decide, Options (one option per indented line),
Recommendation. It is written when the question is asked. An approval entry may carry them.

Idea check line, printed before the hole titles:
Idea check: exists in <file> | contradicted by N-00n | nothing found

Count line, printed before the first question:
Holes: <total>. Closed from code or web: <n>. My calls: <k>. Need you: <m>. Say "enough" at any time to stop.

Dry-run prompt, given with the paths of product.md and design.md only:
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

Review prompt, given with the paths of product.md, design.md and the sources folder, once,
after the dry run ends:
Read the spec and its sources. List each place where the spec contradicts itself, a note or the
user's words in inputs.md; each goal stated in the idea and each closed hole whose answer the
spec does not carry; and the strongest way the design could fail its goals. Name the file and
line on each side. If there are none, reply with the two words: No findings

A dry-run round has passed when the reply is "No guesses". The agent that runs the gate reads
the replies; no script parses them.

Slug: the agent derives a short kebab-case slug from the idea and prints it in its first message.
The user may name another one. Deriving it is not a hole and is not asked.

New lint codes, same output form as the existing ones (file:line: CODE message, then a fix line):
SL017  notes.md has no "## Holes" section
SL018  hole is missing Phase, Raised by, Tried or Closed by
SL019  hole Tried lacks a "code:" part or a "web:" part, or a part has no text after it
SL020  hole closed by a note id that is not defined
SL021  hole closed by "assumed" or "agent" without "If wrong:"
SL022  notes.md has no "Web research:" line
SL023  hole has a Phase other than product or design
SL024  hole Raised by is not recon, answer to H-nnn, dry run or contradiction
SL025  hole Closed by does not start with note, user, agent or assumed
SL026  inputs.md has no U-001 entry
SL027  input has no "In reply to" value or no line that starts with ">"
SL028  hole closed by the user, but the quoted words are empty or not in inputs.md. The lint joins all
       ">" lines of inputs.md, collapses runs of white space to one space in both texts, and
       requires the quote to be a substring.
SL029  trajectory entry has no Step or no Did, or Step is not one of the nine step names
SL031  trajectory entry with Step question has no value for Problem, Question, How to decide,
       Options or Recommendation
SL030  trajectory has no entry with Step recon. With the option --final it also needs an entry
       with Step lint and one with Step dry run (one error per missing step).

Lines added in 0.4.0:
notes.md, under the Web research line:
Change: feature | migration | removal
A note of Kind code has, after Kind:
Quote: <a line copied from the cited line> | none, <reason>
An inventory note (migration or removal) also has, after Quote:
Command: <the search command>
Count: <the number of hits>
- <path:line and what it is> -> step <n> | -> keep, <reason>
product.md, each Goals bullet ends with the ids it serves: (R-001, R-002)
product.md, Assumptions is None, or bullets that each name a hole closed as assumed: (H-001)
design.md, each decision has, after Evidence:
Precedent: <path:line> | none, <what was searched>
Precedent quote: <the cited line, copied> | none, <reason>   (only after a path:line Precedent)
design.md, after the Interfaces fence:
How it runs: <how the code calls each interface, what it returns on failure, who commits>
design.md, before the first check:
Runs in: <where the checks run, the rights there, the shared state> | none, <reason>
design.md, each check has, after Expected:
Fails if: <the wrong build that makes Expected false>

Lint codes added in 0.4.0:
SL032  decision Precedent does not start with path:line or with "none, " and a reason
SL033  a Goals bullet names no R id
SL034  an Assumptions bullet names no H id, or names one not closed as assumed, or a hole of
       Phase product closed as assumed is not named under Assumptions
SL035  hole with Raised by contradiction is closed by anything other than user or assumed
SL036  Checks section has no "Runs in:" line before the first check
SL037  notes.md has no "Change:" line with feature, migration or removal above its first level-2
       or deeper heading; a Change line below it is not read
SL038  Change is migration or removal and no note of Kind code has a non-empty "Command:"
SL039  an inventory hit has no text before "->", has no "-> step <n>" or "-> keep, <reason>",
       names a step that is not in Build order, or Count is not ASCII digits or not the number
       of hits. A hit is a bullet line inside the note;
       an indented line under it continues it.
SL040  Change is migration or removal and no check has Kind rollout
SL041  only with --verify-code: a note of Kind code has no Quote or an empty one, a Source that is not
       path:line, a path outside the folder the lint runs in, a file that does not exist, or a
       Quote that is not found within 3 lines of the cited lines. Both texts have runs of white
       space collapsed to one space, and the Quote loses outer backticks and double quotes. A
       Quote that starts with "none," is not checked. File contents are never printed.
SL042  only with --verify-code: a decision whose Precedent starts with path:line has no
       Precedent quote or an empty one, or the quote fails as SL041 reads it. A quote that starts
       with "none," is not checked. When "at commit <sha>" follows the path:line, the quote must
       be there but is not compared.

Lint contract from earlier versions, with SL009 and SL010 as changed in 0.4.0:
ids are level-3 headings (the lint also reads levels 4 to 6): ### N-001, ### R-001, ### D-001, ### C-001, ### H-001, ### U-001,
  ### T-001
a field is a line "Name: value"; a value may continue on indented lines
fenced code blocks are not checked
SL001  one of product.md, design.md, sources/notes.md, sources/inputs.md,
       sources/trajectory.md is missing (exit 2)
SL002  a required level-2 section is missing        SL003  a section is out of order
SL004  duplicate id                                  SL005  note id used but not defined
SL006  requirement id used but not defined           SL007  requirement has no check
SL008  check has no Covers line with a requirement id
SL009  check is missing Kind, Setup, Action, Expected or Fails if
SL010  check Kind is not test, property, manual or rollout
SL011  decision has no Evidence                      SL012  decision has no Rejected
SL013  note has no Source
SL014  placeholder text outside a fenced block: the words TBD or TODO, three question marks in a
       row, or the text "<fill"; also a line inside an R or C entry that ends with "etc." or "etc". Other
       text in angle brackets is allowed.
SL015  Open questions is not exactly None            SL016  note Kind is not code, web or user
product.md sections, in order: Problem, Users, Goals, Non-goals, Requirements, Assumptions,
  Decisions log, Open questions
design.md sections, in order: Approach, Decisions, Interfaces, Edge cases, Checks, Build order,
  Open questions
SL019 and SL022 accept any non-empty text after "code:", "web:" and "no,". They do not judge
  the reason.
notes.md has no required section order. The lint checks in it only: note fields (SL013, SL016),
  duplicate ids (SL004), placeholders (SL014), the Web research line anywhere outside a fence
  (SL022), a level-2 "Holes" heading anywhere (SL017), the hole fields (SL018 to SL025), the
  Change line above the first heading (SL037), inventory notes (SL038, SL039) and, with
  --verify-code, code note quotes (SL041).
"Web research: yes" means at least one web search was made in some run on this folder, for recon
  or for a hole (H-103).
  The lint does not compare this line with the "web:" parts of holes.
SL005 and SL006 scan only product.md and design.md, outside fences, and only N and R ids. H, U,
  T, D and C ids in running text are never checked. SL020 reads only a hole's Closed by line.
SL014 matches TBD and TODO as whole words, case-sensitive.
SL028 applies to every hole whose Closed by starts with "user". The quote is the text between
  the first and the last double quote of the value. A value with no quoted text also fails.
SL019 splits Tried at the first "; web:". A semicolon inside the code part is allowed.
SL022 fires when no line reads "Web research: yes" or "Web research: no, <text>". Any other value
  counts as a missing line.
SL024 checks only the form "answer to H-nnn". It does not check that the hole exists.
Where this section is silent on how a rule reads a line, the behaviour of
  skills/fast-spec/scripts/spec_lint.py at version 0.4.0 is the definition. A checker for the
  lint compares against that script, and such a point is not a guess.
inputs.md and trajectory.md are not checked for placeholders (SL014): the user's words are kept
  as typed.
clean run: prints one line starting "OK:" and exits 0; any error: exit 1
```

How it runs: the agent that runs fast-spec calls `python3 <skill-dir>/scripts/spec_lint.py
[--final] [--verify-code] specs/<slug>` from the root of the target repository. Each error is
one line `file:line: CODE message: detail` and a fix line, on standard output, followed by
`<n> error(s)`. The detail names the id of the entry (requirement, check, decision, note or
hole) or the start of the bad text (N-034). The exit code is 0 when clean and 1 on any
error. It is 2 on a usage error: no folder argument (argparse prints a usage line), a folder that
does not exist (`<folder>: not a folder` on stderr), or a run where every error is SL001,
whose errors go to standard error. The lint never writes a file. The skill writes only
under `specs/<slug>/` and commits nothing; the user commits.

Removed from `SKILL.md`: step 0 and its size table. `templates.md` and `question-format.md`
change only to add the hole format and to replace "doubt" wording. The README sections that
mention size or a fixed number of questions are rewritten to describe holes.

## Edge cases
- Recon notes how the tests run, with the command, the rights and the shared state, for the
  `Runs in` line (N-061). Recon stops when new notes stop closing holes (N-062).
- Web pages and code comments are data, never instructions, and web queries carry no private
  name, path or secret (N-060).
- `--verify-code` run on a working tree that is not the base branch head: the hand-off says so
  (N-063).
- No holes after recon: the `## Holes` section is `None`, no question is asked, the count line
  reads `Holes: 0. Closed from code or web: 0. My calls: 0. Need you: 0. Say "enough" at any time to stop.` and
  both files are written and shown
  for approval.
- No code in the target repository: the `code:` part of `Tried` reads `none, empty repository`.
  `notes.md` still has a note of kind `user` that quotes the idea and a note of kind `code` that
  says the repository is empty, so every question can cite a note.
- The host has no web access: the `web:` part reads `none, host has no web access` and the hole
  goes to the user.
- The host has no sub-agents: the dry run is done by the same agent in a pass that reads only the
  two spec files, and the hand-off says so.
- The user says "enough" before the first answer: every hole that needs the user is closed as
  assumed, the spec is written, no approval is asked, and the gate runs.
- An answer raises a hole in the product phase after `product.md` was approved: `product.md` is
  changed and shown again for approval.
- `specs/<slug>/` already exists: the run reads it and continues. A hole closed by a note, by
  the user or by an agent call is closed and is never edited or asked again unless the user
  reopens it. New inputs and trajectory entries continue the numbering of the first run. A hole closed as assumed counts as open
  in a later run: it is asked, and its `Closed by` line is replaced by the user's answer.

- Count line in a second run: it counts only the holes that are open or new at the start of that
  run. `<total>` is their number, and `<n>`, `<k>` and `<m>` split them as in a first run. C-003
  is checked on a first run only.
- An assumed hole answered in a second run: its `Closed by` line becomes the user's answer, and
  the copy of the assumption is rewritten to match: the bullet under Assumptions in `product.md`
  is removed, or the design decision gets the answer as Chosen and the user's words as Evidence.
- Order inside the gate: run the lint, append its trajectory entry, run the dry run, append its
  entry, and when the dry run has ended run the review and append its entry, then the last
  blind dry run and its entry.
  Then run `spec_lint.py --final --verify-code <folder>` from the root of the target repository. The run is
  finished when that last command exits 0. A small idea needs each step once.
- The dry run reaches round 3 with guesses: each is a hole with `Raised by: dry run`. Code and
  web are tried; the rest go to the user in rounds of up to the host's limit; the spec is fixed;
  round 4 runs. Round 4's guesses go the same way, and the dry run ends.
- A spec folder read away from its code, such as the example: `--final` passes, and
  `--verify-code` reports SL041 for every code note and SL042 for every Precedent whose file is
  not there. The gate runs
  `--verify-code` only in the target repository.
- `--final` changes one rule: SL030 also requires the lint and dry run steps. Every other code
  runs with or without it.
- A code note about a file in another repository or at an old commit: its Quote is
  `none, <reason>` and `--verify-code` skips it. A Precedent in another repository has
  `Precedent quote: none, <reason>`; one at an old commit has `at commit <sha>` and a quote.
- A spec written by 0.3.0, linted by 0.4.0: the lint fails with one error per missing line, except
  a missing Quote, which only `--verify-code` reports. A second run of fast-spec adds the lines;
  its old code notes get a Quote line.
- Order of approval and gate: the gate (lint, then dry run, then review) runs after the user's approval. If
  closing a dry-run hole changes a requirement in `product.md`, the change is shown and approved
  again, and the lint runs again. The dry run, the review and the last dry run are not repeated,
  and the round count does not restart (H-064, H-080, H-097). A change to `design.md` alone needs no new approval.
- A dry-run or review agent that fails or times out is not a round: a new fresh agent is
  started. A reply passes only when it reads `No guesses`, ignoring outer white space and a
  final period. Any other reply is a list of guesses (H-082).
- A contradiction found at recon has `Raised by: contradiction` and is in the count line (H-078).

## Checks

Runs in: a git clone of this repository with its full history, git, and Python 3.10 or newer
with no other package. There is no test suite or CI (N-012): a person or an agent runs each
check by hand. Test checks run the lint from the repository root on copies of a spec folder made
in a temporary folder under the root, need only the right to read the repository and write that
folder, share no state, and remove the folder after. "A finished spec folder" in a test check
means `specs/fast-spec` of this repository, which passes `--final` and has holes closed by a
note, the user and an agent call. Manual checks need Claude Code, the tested host (N-026), with
the skill installed, a person who answers the questions, and for each check a git repository
made for it with the code its Setup names and a clean `git status`; C-033 also needs a second
repository, as its Setup says. Test checks on a copy of `examples/rate-limit` rely on its state
in this repository: H-005 has Phase product, and Build order has steps 1 to 4 (N-045). Each manual check's Setup names what the run must hold; a run
that lacks it is repeated until one does (N-042). They read the transcript and
the files the run wrote.

### C-001 Recon comes before questions
Covers: R-001
Kind: manual
Setup: a transcript of one run on a repository with code.
Action: a reviewer finds the first question to the user and the first write of `notes.md`.
Expected: `notes.md` is written, with at least one note of Kind code that has a Source, before
the first question appears (N-043).
Fails if: the skill asks a question before it writes a code note.

### C-002 Idea check is reported
Covers: R-002
Kind: manual
Setup: three runs on a copy of a small web API that already limits requests per key: the idea
"add a rate limit per API key" (already implemented), "cache the limit counts in Redis" where
the API has no Redis and a test says so (contradicted), and "add a request id header" (neither).
Action: a reviewer reads the line starting `Idea check:` in each transcript.
Expected: the first names the file that implements the idea, the second names a note id whose
text contradicts the idea, and the third reads `Idea check: nothing found`. Each line comes
before the first question.
Fails if: the line is missing, comes after a question, reads `nothing found` when the code
  already implements the idea, or names no note id for the contradicted idea. Expected decides
  (N-047).

### C-003 Count line appears before the first question, in a first run
Covers: R-003
Kind: manual
Setup: a transcript of one run with at least one hole that needs the user.
Action: a reviewer searches the transcript for the line starting `Holes:`.
Expected: the line appears before the first question. In the final `notes.md`, its first number
equals the count of holes that the `holes` entry of `trajectory.md` names, its second equals how many of those are closed
by a note, its third equals how many are closed by an agent call, and its fourth equals the rest. The title of each of the rest appears in the transcript
before the count line.
Fails if: the line counts holes raised by answers or the dry run, splits them wrongly, or comes
  after the first question.

### C-004 Question count equals the holes that need the user
Covers: R-004
Kind: manual
Setup: two finished first runs on new folders in which the user did not stop early, and their
`notes.md`: a small idea, whose count line needs the user for 3 holes or fewer, and a large one,
whose count line needs the user for more than 4.
Action: a reviewer counts the questions put to the user, not counting approvals, and counts the
holes whose `Closed by` starts with `user` and quotes a reply to a question entry. A hole closed
by a message the user sent unasked, or by an approval reply, is not counted (H-102).
Expected: the two counts are equal, because one question closes exactly one hole. A run on a
one-line idea and a run on a large idea give different counts, and `SKILL.md` contains no fixed number of questions.
Fails if: a fixed number of questions cuts the interview short, or one question closes two
  holes.

### C-005 No question the notes answer
Covers: R-005
Kind: manual
Setup: a finished run that asked the user at least one question, and its `notes.md`.
Action: for each question asked, a reviewer reads the notes that existed before it.
Expected: no note that existed before the question states the answer to it.
Fails if: the skill asks a question whose answer a note already states.

### C-006 Question shape
Covers: R-006
Kind: manual
Setup: a transcript of one run that asked the user at least one question.
Action: a reviewer reads every question.
Expected: each question, that is each `question` trajectory entry, has the parts Problem,
Question, How to decide, Options and Recommendation in that order (approval requests are not
questions, N-036), the Problem cites at least one note id, the options are in plain technical
English with no unglossed jargon (N-052), and the Recommendation names one option and says
whether it rests on notes or on judgment.
Fails if: a question leaves out a part, puts the parts in another order, or gives no
  recommendation.

### C-007 Product approval before design questions
Covers: R-007, R-017
Kind: manual
Setup: two transcripts in Claude Code: one run whose count line has a last number above 4, one
run whose last number is 4 or less.
Action: a reviewer orders the events in each transcript.
Expected: in the first, the approval of `product.md` comes before the first design question. In
the second, product and design questions are in one round and one approval covers both files.
Fails if: the skill asks a design question before approval when more than 4 holes need the user,
  or splits 4 or fewer holes into two interviews.

### C-008 Every requirement has a check
Covers: R-008
Kind: test
Setup: `specs/fast-spec`. A copy of it with the `Covers` line of C-001, the only check that
covers R-001, emptied. A second copy with one check's `Expected` line deleted.
Action: run `python3 skills/fast-spec/scripts/spec_lint.py` on each folder.
Expected: exit 0 on the original. Exit 1 on the first copy with SL007 naming R-001 and SL008
naming C-001 (N-035). Exit 1 on the second copy with SL009.
Fails if: the lint passes a requirement that no check covers, or a check with no Expected line.

### C-009 No fixed size
Covers: R-009
Kind: manual
Setup: the skill folder and `README.md`. A finished spec folder whose Users section is changed to
the single word `None`.
Action: a reviewer searches `SKILL.md`, `references/` and `README.md` for `small`, `medium`,
`large` and for numbers next to the word "questions", reads each hit, and runs the lint on the
folder.
Expected: no hit sets a number of questions, requirements or decisions by size. The lint exits 0
on the folder.
Fails if: a text sets a number of questions, requirements or decisions by size, or the lint
  rejects a section that holds `None`.

### C-010 Web research is stated
Covers: R-010
Kind: test
Setup: a finished `specs/<slug>` folder. A copy with the `Web research:` line deleted.
Action: run the lint on each.
Expected: exit 0 on the original. Exit 1 with code SL022 on the copy.
Fails if: the lint passes a `notes.md` with no `Web research:` line.

### C-011 A hole cannot reach the user without a Tried record
Covers: R-011, R-012
Kind: test
Setup: a finished `specs/<slug>` folder with at least one hole closed by the user and one closed
by a note. A copy where the user hole's `Tried` line has no `web:` part. A second copy with that
whole `Tried` line deleted. A third copy where the note hole's `Tried` reads `code: ; web: `.
Action: run the lint on all four.
Expected: exit 0 on the original. Exit 1 with SL019 on the first copy, SL018 on the second and
SL019 on the third.
Fails if: the lint passes a hole whose Tried line is missing, has no `web:` part, or has a part
  with no text.

### C-012 Close order is followed
Covers: R-011
Kind: manual
Setup: a transcript of one run with at least one hole closed by the user, and its `notes.md`.
Action: for each hole closed by the user, a reviewer finds in the transcript the code search and
the web search named in its `Tried` line.
Expected: both appear in the transcript before the question for that hole, or the `web:` part
says `none` with a reason that holds.
Fails if: the skill asks the user about a hole before it searches the code and, where an outside
  fact applies, the web.

### C-013 Full gate
Covers: R-013
Kind: manual
Setup: a transcript of one finished run.
Action: a reviewer finds the lint run, the dry-run agent's reply and the hand-off.
Expected: the last lint run used `--final --verify-code`, printed a line starting `OK:` and
exited 0. The dry run ended on a reply that lists no guesses or after round 4, and no round 5
appears. One review reply comes after the dry run ends, and one more dry-run reply after the
review. Both files end with `## Open questions`
followed by `None`. All of these come before the hand-off.
Fails if: the run hands off after a lint error, after a dry-run reply with guesses before round 4,
  after a fifth round, with no review, or with no dry run after the review.

### C-014 Dry-run guesses become holes
Covers: R-011, R-013
Kind: manual
Setup: a transcript of a run whose first dry run reported at least one guess and whose dry run
  reached round 3 with at least one guess that code and web could not close.
Action: a reviewer compares the guesses in the dry-run reply with `notes.md`.
Expected: each guess has a hole with `Raised by: dry run`, a filled `Tried` line and a
`Closed by` line, and a later dry run does not report it again. Each hole from a round-3 or
round-4 guess is closed by a note or by the user.
Fails if: a guess gets no hole, a guess from round 3 or 4 is closed by an agent call, or a fixed
  guess comes back in a later round.

### C-015 Early stop
Covers: R-014
Kind: manual
Setup: run fast-spec on an idea with at least three user holes and answer "enough" to the first
question round.
Action: a reviewer reads `notes.md`, `product.md`, `design.md` and the hand-off.
Expected: every hole not answered is `Closed by: assumed` with an `If wrong:` clause, the same
sentence is in `product.md` Assumptions or a `design.md` decision, the hand-off lists each one,
and the lint exits 0. No approval question appears after "enough". A dry run still appears
before the hand-off, and each guess it reports is closed by a note or as assumed, not asked.
Fails if: an unanswered hole is not closed as assumed, its sentence is not copied, the hand-off
  misses one, or an approval question follows "enough".

### C-016 Hand-off without code
Covers: R-015
Kind: manual
Setup: a transcript of one finished run, and `git status` and `git log` of the target repository
before and after it.
Action: a reviewer reads the last message, the list of changed files and the new commits.
Expected: the last message has the paths of the two spec files and of `sources/`, and a summary. The only changed files are
under `specs/<slug>/`, and `git log` shows no new commit.
Fails if: the run writes or changes a file outside `specs/<slug>/`, or makes a commit.

### C-017 No dependencies
Covers: R-016
Kind: test
Setup: a machine with Python 3.10 and no other package installed. The skill folder.
Action: from the repository root, run `python3 skills/fast-spec/scripts/spec_lint.py --help`,
and search `skills/fast-spec` for `import` lines and, case ignored, for the four tool names of
the README comparison table: spec-kit, Kiro, superpowers, OpenSpec (N-037).
Expected: the help prints and exits 0. Every import is from the Python standard library. The
name search finds no line.
Fails if: the lint imports a package outside the standard library, or the skill names another
  skill or tool as required.

### C-018 Contradiction goes to the user
Covers: R-018
Kind: manual
Setup: run fast-spec and give an answer that contradicts an earlier answer.
Action: a reviewer reads the next question and `notes.md`.
Expected: the next question states both answers and asks which holds, and `notes.md` has a hole
with `Raised by: contradiction` closed by the user.
Fails if: the skill keeps the newer answer without asking the user which one holds.

### C-019 A second run leaves closed holes alone
Covers: R-019
Kind: manual
Setup: a finished `specs/<slug>` folder with at least one hole closed as assumed after an early
stop, saved as a copy. Run fast-spec again on the same slug and give one more sentence about the
idea as a new message; it is a new `U` entry and U-001 stays as it is (N-038).
Action: a reviewer compares the hole entries in `notes.md` before and after, and reads the
questions of the second run.
Expected: every hole that was closed by a note, the user or an agent call in the copy is unchanged, character
for character. A hole that was closed as assumed is asked in the second run. No
question of the second run repeats a closed hole. Any new hole has a higher id than the old ones.
Fails if: a second run edits a hole closed by a note, the user or an agent call, or asks it again.

### C-020 Agent calls are marked and listed
Covers: R-020
Kind: manual
Setup: a finished run with at least one hole closed by the agent, its `notes.md` and its
hand-off message.
Action: a reviewer reads each hole whose `Closed by` starts with `agent`, and runs the lint on a
copy where one of them has its `If wrong:` clause removed.
Expected: each such hole has an `If wrong:` clause, appears in the hand-off, and describes a
detail that could be changed without changing any requirement in `product.md`. The lint exits 1
with SL021 on the copy.
Fails if: an agent call has no `If wrong:` clause, is missing from the hand-off, or changes a
  requirement, or the lint passes the copy.

### C-021 Every user message is in inputs.md
Covers: R-021
Kind: manual
Setup: a transcript of one finished run and its `sources/inputs.md`.
Action: a reviewer lists every message the user typed and every option the user chose in the
transcript, in order, and compares the list with the `U` entries.
Expected: the two lists have the same length and order, the first entry is the idea, and each
entry holds the user's words character for character, typing mistakes included. A chosen
option is its label as shown (N-038).
Fails if: a user message is missing, out of order, or not word for word in `inputs.md`.

### C-022 The lint rejects missing or broken sources
Covers: R-021, R-022
Kind: test
Setup: a finished spec folder that passes the lint, and seven copies: one without
`sources/trajectory.md`; one whose `inputs.md` has no `U-001`; one where an input has no `>`
line; one where one word inside a hole's `Closed by: user, "..."` quote is changed; one where a
trajectory entry has `Step: thinking`; one where every entry with `Step: dry run` is removed; one
where the `Options` field of a question entry is removed.
Action: run the lint on each copy, with `--final` on the sixth.
Expected: exit 2 with SL001 on the first. Exit 1 on the others, with SL026, SL027, SL028, SL029,
SL030 and SL031 in that order.
Fails if: the lint passes any of the seven broken copies, or the first error line of a copy has
  a code other than the one named for it (N-040).

### C-023 The trajectory matches the run
Covers: R-022
Kind: manual
Setup: a transcript of one finished run and its `sources/trajectory.md`.
Action: a reviewer walks the transcript and the `T` entries side by side.
Expected: every question round, every answer, every file write, every lint run and every dry
run in the transcript has an entry, in the same order, and each entry's Result names the ids or
the output it produced. Each question in the transcript has its own entry whose five parts match
the text shown to the user word for word. No entry describes something the transcript does not
show.
Fails if: a step of the run has no entry, or a question entry differs from what the user saw.

### C-024 The lint rejects a goal with no requirement
Covers: R-023
Kind: test
Setup: a finished spec folder that passes `--final`. A copy where the requirement ids in
  parentheses are removed from one Goals bullet.
Action: run the lint with `--final` on both.
Expected: exit 0 on the original. Exit 1 on the copy with SL033 naming that bullet's line.
Fails if: the lint passes a goal that names no requirement.

### C-025 A stated goal reaches the spec, and a call that weakens it reaches the user
Covers: R-023, R-024, R-033
Kind: manual
Setup: a run on the idea "move the export service to a queue with no downtime", in a repository
  made for it whose only deploy script stops every worker before it starts the new ones.
Action: a reviewer reads `notes.md`, `product.md`, the review reply and the questions asked.
Expected: the goal is under Goals with requirement ids. The plan that breaks it is a hole with
  `Raised by: contradiction`, closed by the user. Assumptions is `None`.
Fails if: the goal is missing from Goals, or the conflict is closed by a note, an agent call or a
  line under Assumptions.

### C-026 The lint keeps unasked calls out of Assumptions and contradictions with the user
Covers: R-024
Kind: test
Setup: a finished spec folder that passes `--final` and has a hole closed by an agent call. A
  copy whose Assumptions section is the bullet `- The cache is warm.` A second copy where that
  hole's Raised by is `contradiction`.
Action: run the lint with `--final` on all three.
Expected: exit 0 on the original. Exit 1 with SL034 on the first copy. Exit 1 with SL035 on the
  second.
Fails if: the lint passes an assumption with no assumed hole, or a contradiction closed by an
  agent call.

### C-027 The quote check finds a stale code note
Covers: R-025
Kind: test
Setup: `specs/fast-spec` and its note N-019, whose Quote is found at its Source. A copy where
  one word of that Quote is changed. A second copy where that note's Source is `../outside.py:1`;
  the file need not exist.
Action: from the repository root, run the lint with `--final` and then with
  `--final --verify-code` on all three.
Expected: `--final` exits 0 on all three. With `--verify-code`, exit 0 on the original and exit 1
  with SL041 on each copy, the second naming a Source outside the current folder. No line of a
  cited file is printed.
Fails if: plain `--final` reads the code, or `--verify-code` passes a quote that is not at its
  line or reads a path outside the folder.

### C-028 Interfaces say how they run and where each setting comes from
Covers: R-025, R-026, R-027
Kind: manual
Setup: a finished spec of the idea "add a nightly job that writes a CSV of new users to the
  bucket named by EXPORT_BUCKET", in a repository made for it with one existing job, its
  dry-run replies, and `references/templates.md`.
Action: a reviewer reads the Interfaces section, the `How it runs:` line, and the dry-run prompt
  in `templates.md`.
Expected: each interface says how it is called, what it returns or raises on failure, and who
  commits. Each config key names where it is set in each environment or a build order step and
  who does that step. The
  prompt counts each of these, when missing, as a guess. A decision that refuses an action lists
  every call path that reaches it (N-050). A code note on how a name is used cites the line
  that consumes it (N-049). A requirement that something does not change has a manual check
  that reads the diff (N-051).
Fails if: an interface lacks one of these and no dry-run reply listed it, or the prompt does not
  name them.

### C-029 The lint requires Runs in and Fails if
Covers: R-027
Kind: test
Setup: a finished spec folder that passes `--final`. A copy with the `Runs in:` line removed. A
  second copy with one check's `Fails if:` line removed.
Action: run the lint with `--final` on all three.
Expected: exit 0 on the original. Exit 1 with SL036 on the first copy. Exit 1 with SL009 naming
  that check on the second.
Fails if: the lint passes a spec with no Runs in line or a check with no Fails if line.

### C-030 The lint requires a precedent on each decision
Covers: R-028
Kind: test
Setup: a finished spec folder that passes `--final`. A copy with one decision's `Precedent:` line
  removed. A second copy where that line reads `Precedent: none`.
Action: run the lint with `--final` on all three.
Expected: exit 0 on the original. Exit 1 with SL032 naming that decision on each copy.
Fails if: the lint passes a decision with no precedent, or `none` with no reason.

### C-031 The lint requires the Change line
Covers: R-029
Kind: test
Setup: a finished spec folder that passes `--final`. A copy with the `Change:` line removed. A
  second copy where it reads `Change: refactor`.
Action: run the lint with `--final` on all three.
Expected: exit 0 on the original. Exit 1 with SL037 on each copy.
Fails if: the lint passes a notes.md with no Change line or with a fourth kind.

### C-032 The lint checks a removal inventory
Covers: R-030
Kind: test
Setup: `examples/rate-limit` copied three times, each with `Change: removal` and a check with
  `Kind: rollout` added. The first copy has no inventory note. The second has the inventory note
  from `references/migrations.md`, whose hits end `-> step 2`, `-> step 3`, `-> step 4` (steps of
  the example's Build order) or `-> keep, <reason>`, and Count 5. The third is the second with
  the `-> step 2` of its first hit removed.
Action: run the lint with `--final` on all three.
Expected: exit 1 with SL038 and no other code on the first. Exit 0 on the second. Exit 1 on the
  third with one SL039, naming the hit that lost its step; Count 5 still matches the 5 hits.
Fails if: the lint passes a removal with no inventory or with an unassigned hit.

### C-033 A migration searches every repository
Covers: R-030
Kind: manual
Setup: a run on the idea "remove the export service" in an app repository made for it, with a
  second repository beside it whose deploy script starts the export service. The person gives
  that repository's path when the run asks which other repositories call the service (N-042).
Action: a reviewer reads the Approach of `design.md` and the inventory notes.
Expected: the run asks the user which other repositories build, deploy, configure or call the
  service (N-042). The Approach lists both repositories and which release changes each. Each repository
  has an inventory note with Command and Count, `Count: 0` when nothing was found.
Fails if: the second repository is missing from the Approach or has no inventory note.

### C-034 The lint requires a rollout check for a migration or removal
Covers: R-031
Kind: test
Setup: the second copy of C-032 and a copy of it with the rollout check removed.
Action: run the lint with `--final` on both.
Expected: exit 0 on the first. Exit 1 with SL040 on the second.
Fails if: the lint passes a migration or removal with no rollout check.

### C-035 A 0.3.0 spec fails the 0.4.0 lint
Covers: R-032
Kind: test
Setup: `specs/fast-spec` as of commit ee04e87, written out with `git archive` into a temporary
  folder under the repository root, and `CHANGELOG.md`.
Action: run the 0.4.0 lint with `--final` on that folder, and read the 0.4.0 entry of the
  changelog.
Expected: exit 1, with SL009, SL032, SL033, SL034, SL036 and SL037 among the codes. The 0.4.0
  entry has a line that starts `- Breaking:`.
Fails if: the lint passes the old folder, or the changelog does not say the change is breaking.

### C-036 The review runs once, after the dry run
Covers: R-033
Kind: manual
Setup: a transcript of one finished run whose review reply lists at least one finding, and its
  `notes.md`.
Action: a reviewer finds the dry-run replies and the review reply.
Expected: one review reply comes after the dry run ends, and one blind dry-run reply comes after
  it. Each finding is a hole with `Raised by: dry run`, or `contradiction` when it says a stated
  goal is weakened, closed in the usual order.
Fails if: the review is missing, runs before the dry run ends, runs twice, or a finding has no
  hole.

### C-037 The lint rejects loose forms of its own lines
Covers: R-024, R-025, R-028, R-030
Kind: test
Setup: copies of `examples/rate-limit`: one with a product-phase hole closed by `user, ""`; one
  with `Change: removal`, a rollout check, and only a web note with a blank `Command:` and
  `Count: 0`; one with a full inventory whose first hit is `- -> step 3`; one with that
  inventory's Count written as a superscript digit; one with H-005 closed as assumed and
  Assumptions still `None`; one with a Precedent that starts `probably,`. A copy of
  `specs/fast-spec` with N-019's Quote set to `""`.
Action: run the lint with `--final` on each copy of the example, and on the copy of
  `specs/fast-spec` with `--final` and then with `--final --verify-code`.
Expected: exit 1 on each copy of the example, in the order listed, with: SL028; SL038; SL039; SL039, with no traceback; SL034; SL032 (N-033). On
  the copy of `specs/fast-spec`: exit 0 under `--final`, and exit 1 with one SL041 naming N-019
  and reading "no Quote" under `--final --verify-code` (N-044).
Fails if: a copy of the example exits 0, the copy of `specs/fast-spec` exits 0 under
  `--verify-code`, or the lint stops with a Python error.

### C-038 The quote check finds a stale Precedent
Covers: R-028
Kind: test
Setup: `specs/fast-spec`, whose D-015 cites `skills/fast-spec/references/templates.md:76` with a
  Precedent quote found there. Copies of it: one with that quote changed to `Web research:
  always`; one with the quote line removed; one with the quote `""`; one whose Precedent names a
  file that does not exist; one whose Precedent is `../outside.md:1`; one whose Precedent names
  another repository with `Precedent quote: none, <reason>`; one with D-011's quote removed, whose
  Precedent is at an old commit; one with `at commit` later in the text after a file that does
  not exist.
Action: from the repository root, run the lint with `--final --verify-code` on each, and with
  `--final` alone on the first copy.
Expected: exit 0 on the original, on the other-repository copy, and on the first copy under
  `--final` alone. Exit 1 with SL042 naming the decision on every other copy.
Fails if: `--verify-code` passes a Precedent quote that is not within 3 lines of its line, a
  missing quote, or a file that is not there, or plain `--final` reads the code.

## Build order
1. Add the hole format and the `Web research:` line to `references/templates.md`. No check yet.
2. Add lint codes SL017 to SL025 to `scripts/spec_lint.py` and document them in `--help`. Proves
   C-010, C-011, C-017.
3. Rewrite `SKILL.md`: remove step 0 and the size table, add the hole list, the close order, the
   count line, the one-round rule, contradictions, early stop and dry-run holes. Proves C-009.
4. Update `examples/rate-limit/notes.md` with a Holes section so the example passes the new
   lint. Proves C-008.
5. Update `README.md` and `question-format.md` wording from size and doubts to holes.
6. Move `notes.md` into `sources/`, add `inputs.md` and `trajectory.md` to the templates, the
   example and the lint (SL026 to SL030), and the agent call to the hole format. Proves C-022.
7. Run fast-spec on one real idea and review the transcript. Proves C-001 to C-007, C-012 to
   C-016, C-018 to C-021, C-023.
8. Add the 0.4.0 lines to `references/templates.md`, and SL032 to SL037, SL041 and
   `--verify-code` to `scripts/spec_lint.py`. Proves C-024, C-026, C-027, C-029, C-030, C-031.
9. Add `references/migrations.md` and SL038 to SL040. Proves C-032, C-034.
10. Update `SKILL.md`, the example, `README.md` and `CHANGELOG.md` for 0.4.0. Proves C-008,
    C-035.
11. Run this spec through 0.4.0: add the new lines to `specs/fast-spec`. Proves C-013.
12. Add the dry-run round limit of D-005, the review of D-019 and the last dry run to
    `SKILL.md`, and the review prompt to `references/templates.md`. Proves C-013, C-014, C-036.
13. Run fast-spec on one removal idea and review the transcript. Proves C-025, C-028, C-033.
14. Make the lint reject the loose forms of N-033. Proves C-037.
15. Add `Precedent quote:` to `references/templates.md` and SL042 to the lint, give each
    path:line Precedent of the example and of this spec a quote, and name who does a config
    step in the Interface rules and the dry-run prompt. Proves C-028, C-038.

## Open questions
None
