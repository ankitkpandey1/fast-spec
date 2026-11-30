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

## Decisions

### D-001 Holes are recorded in notes.md
Chosen: `notes.md` gets a `## Holes` section after the notes. Each hole is a `### H-001` entry
with the fields Phase, Raised by, Tried and Closed by, in the shape given under Interfaces. When
a run has no holes the section holds the single word `None`.
Rejected: keeping the hole list only in the chat, because R-003, R-004, R-011 and R-012 could not
be checked afterwards. A separate `holes.md` file, because a fourth file adds reading for no gain.
Evidence: N-014, N-009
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
Revisit when: a host gives the lint a way to see real tool calls, so the record can be verified
and not only required.

### D-003 The hole count is shown before the first question
Chosen: before the first question the agent prints the title of each hole that needs the user,
one per line, then one count line in this form:
`Holes: <total>. Closed from code or web: <n>. My calls: <k>. Need you: <m>. Say "enough" at any time to stop.`
The line counts the holes raised by recon: `<total>` is the number of holes with
`Raised by: recon`, `<n>` is how many of those are closed by a note, `<k>` is how many are closed
by an agent call, and `<m>` is the rest. The
sentence about "enough" is always printed, also when `<m>` is 0.
Rejected: showing the count only in the hand-off, because the user could not judge the length of
the interview up front.
Evidence: the user chose "Open doubts decide", whose description said it shows the count up front
(N-002)
Revisit when: users report the line as noise.

### D-004 One interview when the user's holes fit one question round
Chosen: after recon, take the `<m>` of the count line: the holes raised by recon that need the
user, product and design together. If `<m>` is no more than the number of questions the host's
question tool takes in one call, they are asked in one round and the user approves both files at
the end. That number is 4 in Claude Code (N-011) and 4 for a host with no question tool. Otherwise the
product holes are asked first and `product.md` is approved before design holes are asked.
Rejected: a size label such as tiny, because the user chose "No label, holes drive it". Always
two interviews, because the user chose that the number of interviews adapts.
Evidence: N-013, N-011
Revisit when: users approve combined specs that later turn out wrong in intent.

### D-005 Dry-run guesses become holes and follow the same close order
Chosen: every guess the fresh agent reports is added as a hole with `Raised by: dry run`. It is
closed by code, then web, then the user, like any other hole. The dry run repeats until it
reports no guess. There is no round limit. After an early stop the dry run still runs: a guess
that code and web cannot close is closed as assumed and is not asked. A marked assumption is not
a guess.
Rejected: a fixed limit of two rounds before asking the user, because the user said it should
check code and web and ask only if those fail. Asking the user after every round, for the same
reason.
Evidence: N-014
Revisit when: a run loops more than 5 dry-run rounds on the same guess.

### D-006 A contradiction is a hole that always goes to the user
Chosen: when an answer contradicts a note or an earlier answer, the agent adds a hole with
`Raised by: contradiction` whose title names both sides. Its `Tried` line has the usual two parts: `code:` names the two sources that disagree, and `web:`
is `none, a contradiction is not an outside fact`. It is closed only by the user, never by assumption unless the user stopped early.
Rejected: letting the newest answer win silently, because the user may have misread the earlier
question and the spec would hide the conflict.
Evidence: N-013
Revisit when: never observed in practice after 20 runs.

### D-007 Early stop closes holes as assumptions that state the damage
Chosen: when the user says to stop, each open hole gets `Closed by: assumed, <the call>. If
wrong: <what breaks>.` and the same sentence is copied under Assumptions in `product.md` (product
holes) or as a decision in `design.md` (design holes). A design hole becomes a full decision entry: Chosen is the call, Rejected is the other reading,
Evidence is `user stopped early, H-00n`, and Revisit when is `the user answers H-00n`. The
`If wrong:` clause appears word for word in both places. The hand-off lists them. After
an early stop no approval is asked: the files are written, the gate runs, and the hand-off
follows.
Rejected: refusing to finish, because the user chose "Finish with marked guesses".
Evidence: N-002
Revisit when: builders are found to ignore the marked assumptions.

### D-008 notes.md states whether the web was searched
Chosen: `notes.md` has a line `Web research: yes` or `Web research: no, <reason>` directly under
the idea line, which is the line that starts `Idea (user's words):`.
Rejected: inferring it from the presence of web notes, because a search that found nothing leaves
no note.
Evidence: N-014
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
Revisit when: a run's trajectory passes about 100 entries and becomes hard to read.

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

Dry-run prompt, given with product.md and design.md only:
Outline the checker you would build from these files. List everything you had to guess: only
points where a different reading would change the checker or the build and the two files give no
way to choose. Statements under Assumptions are decided, do not list them. If there are none,
reply with the two words: No guesses

The dry run has passed when the reply contains "No guesses" and lists none. The agent that runs
the gate reads the reply; no script parses it.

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
SL028  hole closed by the user, but the quoted words are not in inputs.md. The lint joins all
       ">" lines of inputs.md, collapses runs of white space to one space in both texts, and
       requires the quote to be a substring.
SL029  trajectory entry has no Step or no Did, or Step is not one of the nine step names
SL031  trajectory entry with Step question has no value for Problem, Question, How to decide,
       Options or Recommendation
SL030  trajectory has no entry with Step recon. With the option --final it also needs an entry
       with Step lint and one with Step dry run (one error per missing step).

Existing lint contract, unchanged:
ids are level-3 headings: ### N-001, ### R-001, ### D-001, ### C-001, ### H-001, ### U-001,
  ### T-001
a field is a line "Name: value"; a value may continue on indented lines
fenced code blocks are not checked
SL001  one of product.md, design.md, sources/notes.md, sources/inputs.md,
       sources/trajectory.md is missing (exit 2)
SL002  a required level-2 section is missing        SL003  a section is out of order
SL004  duplicate id                                  SL005  note id used but not defined
SL006  requirement id used but not defined           SL007  requirement has no check
SL008  check has no Covers line with a requirement id
SL009  check is missing Kind, Setup, Action or Expected
SL010  check Kind is not test, property or manual
SL011  decision has no Evidence                      SL012  decision has no Rejected
SL013  note has no Source
SL014  placeholder text outside a fenced block: the words TBD or TODO, three question marks in a
       row, or the text "<fill"; also a line inside an R or C entry that ends with "etc." Other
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
  (SL022), a level-2 "Holes" heading anywhere (SL017) and the hole fields (SL018 to SL025).
"Web research: yes" means at least one web search was made in the run, for recon or for a hole.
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
  skills/fast-spec/scripts/spec_lint.py at version 0.3.0 is the definition. A checker for the
  lint compares against that script, and such a point is not a guess.
inputs.md and trajectory.md are not checked for placeholders (SL014): the user's words are kept
  as typed.
clean run: prints one line starting "OK:" and exits 0; any error: exit 1
```

Removed from `SKILL.md`: step 0 and its size table. `templates.md` and `question-format.md`
change only to add the hole format and to replace "doubt" wording. The README sections that
mention size or a fixed number of questions are rewritten to describe holes.

## Edge cases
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
  entry, and when the reply is "No guesses" run `spec_lint.py --final <folder>`. The run is
  finished when that last command exits 0. A small idea needs each of the three once.
- Order of approval and gate: the gate (lint, then dry run) runs after the user's approval. If
  closing a dry-run hole changes a requirement in `product.md`, the change is shown and approved
  again, and the gate runs again. A change to `design.md` alone needs no new approval.

## Checks

### C-001 Recon comes before questions
Covers: R-001
Kind: manual
Setup: a transcript of one run on a repository with code.
Action: a reviewer finds the first question to the user and the first write of `notes.md`.
Expected: `notes.md` is written, with at least one note that has a Source, before the first
question appears.

### C-002 Idea check is reported
Covers: R-002
Kind: manual
Setup: three runs: an idea the target repository already implements, an idea that rests on an
assumption the code contradicts, and an idea with neither problem.
Action: a reviewer reads the line starting `Idea check:` in each transcript.
Expected: the first names the file that implements the idea, the second names a note id whose
text contradicts the idea, and the third reads `Idea check: nothing found`. Each line comes
before the first question.

### C-003 Count line appears before the first question, in a first run
Covers: R-003
Kind: manual
Setup: a transcript of one run with at least one hole that needs the user.
Action: a reviewer searches the transcript for the line starting `Holes:`.
Expected: the line appears before the first question. In the final `notes.md`, its first number
equals the count of holes with `Raised by: recon`, its second equals how many of those are closed
by a note, its third equals how many are closed by an agent call, and its fourth equals the rest. The title of each of the rest appears in the transcript
before the count line.

### C-004 Question count equals the holes that need the user
Covers: R-004
Kind: manual
Setup: a finished first run on a new folder in which the user did not stop early, and its
`notes.md`.
Action: a reviewer counts the questions put to the user, not counting approvals, and counts the
holes whose `Closed by` starts with `user`.
Expected: the two counts are equal, because one question closes exactly one hole. A run on a
one-line idea and a run on a large idea give different counts, and `SKILL.md` contains no fixed number of questions.

### C-005 No question the notes answer
Covers: R-005
Kind: manual
Setup: a finished run and its `notes.md`.
Action: for each question asked, a reviewer reads the notes that existed before it.
Expected: no note that existed before the question states the answer to it.

### C-006 Question shape
Covers: R-006
Kind: manual
Setup: a transcript of one run.
Action: a reviewer reads every question.
Expected: each has the parts Problem, Question, How to decide, Options and Recommendation in that
order, the Problem cites at least one note id, and the Recommendation names one option and says
whether it rests on notes or on judgment.

### C-007 Product approval before design questions
Covers: R-007, R-017
Kind: manual
Setup: two transcripts in Claude Code: one run whose count line has a last number above 4, one
run whose last number is 4 or less.
Action: a reviewer orders the events in each transcript.
Expected: in the first, the approval of `product.md` comes before the first design question. In
the second, product and design questions are in one round and one approval covers both files.

### C-008 Every requirement has a check
Covers: R-008
Kind: test
Setup: a finished `specs/<slug>` folder. A copy of it with one check's `Covers` line emptied. A
second copy with one check's `Expected` line deleted.
Action: run `python3 skills/fast-spec/scripts/spec_lint.py` on each folder.
Expected: exit 0 on the original. Exit 1 on the first copy with SL007 or SL008 naming the
requirement or the check. Exit 1 on the second copy with SL009.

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

### C-010 Web research is stated
Covers: R-010
Kind: test
Setup: a finished `specs/<slug>` folder. A copy with the `Web research:` line deleted.
Action: run the lint on each.
Expected: exit 0 on the original. Exit 1 with code SL022 on the copy.

### C-011 A hole cannot reach the user without a Tried record
Covers: R-011, R-012
Kind: test
Setup: a finished `specs/<slug>` folder with at least one hole closed by the user and one closed
by a note. A copy where the user hole's `Tried` line has no `web:` part. A second copy with that
whole `Tried` line deleted. A third copy where the note hole's `Tried` reads `code: ; web: `.
Action: run the lint on all four.
Expected: exit 0 on the original. Exit 1 with SL019 on the first copy, SL018 on the second and
SL019 on the third.

### C-012 Close order is followed
Covers: R-011
Kind: manual
Setup: a transcript of one run and its `notes.md`.
Action: for each hole closed by the user, a reviewer finds in the transcript the code search and
the web search named in its `Tried` line.
Expected: both appear in the transcript before the question for that hole, or the `web:` part
says `none` with a reason that holds.

### C-013 Full gate
Covers: R-013
Kind: manual
Setup: a transcript of one finished run.
Action: a reviewer finds the lint run, the dry-run agent's reply and the hand-off.
Expected: the last lint run printed a line starting `OK:` and exited 0, the last dry-run reply
lists no guesses, both files end with `## Open questions` followed by `None`, and all three come
before the hand-off.

### C-014 Dry-run guesses become holes
Covers: R-011, R-013
Kind: manual
Setup: a transcript of a run whose first dry run reported at least one guess.
Action: a reviewer compares the guesses in the dry-run reply with `notes.md`.
Expected: each guess has a hole with `Raised by: dry run`, a filled `Tried` line and a
`Closed by` line, and a later dry run does not report it again.

### C-015 Early stop
Covers: R-014
Kind: manual
Setup: run fast-spec on an idea with at least three user holes and answer "enough" to the first
question round.
Action: a reviewer reads `notes.md`, `product.md`, `design.md` and the hand-off.
Expected: every hole not answered is `Closed by: assumed` with an `If wrong:` clause, the same
sentence is in `product.md` Assumptions or a `design.md` decision, the hand-off lists each one,
and the lint exits 0. No approval question appears after "enough". A dry run still appears
before the hand-off and its last reply lists no guesses.

### C-016 Hand-off without code
Covers: R-015
Kind: manual
Setup: a transcript of one finished run and `git status` of the target repository.
Action: a reviewer reads the last message and the list of changed files.
Expected: the last message has the paths of the two spec files and of `sources/`, and a summary. The only changed files are
under `specs/<slug>/`.

### C-017 No dependencies
Covers: R-016
Kind: test
Setup: a machine with Python 3.10 and no other package installed. The skill folder.
Action: run `python3 scripts/spec_lint.py --help`, and search the skill folder for `import`
lines and for names of other skills or tools.
Expected: the help prints and exits 0. Every import is from the Python standard library. No
other skill or tool is named as required.

### C-018 Contradiction goes to the user
Covers: R-018
Kind: manual
Setup: run fast-spec and give an answer that contradicts an earlier answer.
Action: a reviewer reads the next question and `notes.md`.
Expected: the next question states both answers and asks which holds, and `notes.md` has a hole
with `Raised by: contradiction` closed by the user.

### C-019 A second run leaves closed holes alone
Covers: R-019
Kind: manual
Setup: a finished `specs/<slug>` folder, saved as a copy. Run fast-spec again on the same slug
with one new sentence added to the idea.
Action: a reviewer compares the hole entries in `notes.md` before and after, and reads the
questions of the second run.
Expected: every hole that was closed by a note, the user or an agent call in the copy is unchanged, character
for character. A hole that was closed as assumed is asked in the second run. No
question of the second run repeats a closed hole. Any new hole has a higher id than the old ones.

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

### C-021 Every user message is in inputs.md
Covers: R-021
Kind: manual
Setup: a transcript of one finished run and its `sources/inputs.md`.
Action: a reviewer lists every message the user typed and every option the user chose in the
transcript, in order, and compares the list with the `U` entries.
Expected: the two lists have the same length and order, the first entry is the idea, and each
entry holds the user's words character for character, typing mistakes included.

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

## Open questions
None
