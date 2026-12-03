# Trajectory: fast-spec

This run used the 0.1 flow for its interview. The entries were written from the session record
after the steps, not when each step ended.

### T-001 Read the first version of the skill and reused the web notes
Step: recon
Did: Read SKILL.md, templates.md, question-format.md and spec_lint.py at commit c4177c0. Reused
  the web research on other spec tools made before the first version was written.
Result: N-001 to N-012.

### T-002 Asked what decides the number of questions
Step: question
Did: Asked the user to close H-001. No hole list, idea check line or count line was printed
  first.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: What should decide how many questions fast-spec asks in an interview?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. Open doubts decide (Recommended): No fixed number. It lists the doubts recon could not
     settle, asks all that change the build or the check, and stops when none are left. It shows
     the count up front. Rests on N-004, N-007.
  2. Size estimate, then adjusts: Starts from a number based on idea size, raises or lowers it
     as answers open or close doubts. Still a number, so some doubts can be cut.
  3. You set it per run: You say quick, normal or deep at the start. Predictable length; a quick
     run on a hard idea leaves guesses.
Recommendation: Open doubts decide, marked in the option.
Result: Answered in U-004.

### T-003 Asked what else adapts
Step: question
Did: Asked the user to close H-002.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: Besides the question count, which of these should also adapt to the idea? Pick all
  that apply.
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. Spec length: No caps on requirements or decisions. A one-line idea gets a few lines;
     sections with nothing to say are one line.
  2. Recon and research depth: Reads and searches only until the open doubts stop shrinking. No
     web search when the idea needs no outside fact.
  3. Number of interviews: A tiny idea gets one combined interview and still two files. Larger
     ideas keep product first, then design.
  4. Gate strictness: A tiny idea skips the fresh-agent checker dry run and runs the lint only.
     Faster, weaker proof.
Recommendation: none marked.
Result: Answered in U-005.

### T-004 Asked what happens on an early stop
Step: question
Did: Asked the user to close H-003.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: You say 'enough' while doubts remain. What should fast-spec do?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. Finish with marked guesses (Recommended): Writes the spec. Each leftover doubt is an
     assumption that says what breaks if it is wrong, and the hand-off lists them. My judgment;
     no note supports either side.
  2. Refuse to finish: Leaves the doubts under Open questions, so the gate fails and the spec is
     not handed off until you answer.
Recommendation: Finish with marked guesses, marked in the option.
Result: Answered in U-006.

### T-005 The user answered the product questions
Step: answer
Did: Recorded the answers.
Result: U-004 to U-006. H-001 to H-003 closed.

### T-006 Wrote product.md
Step: write
Did: Wrote product.md with 16 requirements and showed a summary.
Result: R-001 to R-016.

### T-007 Asked for approval of product.md
Step: approval
Did: Asked for approval of the summary.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: Is this product spec for fast-spec right, so the design questions can start?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. Approved (Recommended): The 16 requirements match what you want. Design questions come
     next.
  2. Change something: Tell me what is wrong or missing; I fix product.md and show it again.
Recommendation: Approved, marked in the option.
Result: U-007.

### T-008 Asked what makes an idea tiny
Step: question
Did: Asked a design question about a label for small ideas.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: What should make an idea count as tiny?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. 4 or fewer open doubts (Recommended): Counted after recon, product and design together.
     They fit one question round (N-011). A rule anyone can check from notes.md.
  2. Agent judges: The agent says tiny with a one-line reason. Flexible, but two runs on the
     same idea can differ and no one can check it.
  3. Only when you say so: Every run is full unless you say 'quick'. Most predictable; small
     ideas cost more unless you remember to say it.
Recommendation: 4 or fewer open doubts, marked in the option.
Result: Answered in U-008 with a question back.

### T-009 Asked what happens when a tiny run grows
Step: question
Did: Asked a design question about new doubts.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: A run started as tiny, then answers raised more doubts. What should happen?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. Becomes a full run (Recommended): Once total doubts pass the tiny line, it asks for product
     approval and runs the dry run. My judgment: the gate should match what the idea turned out
     to be.
  2. Stays tiny: The mode set at the start holds. Faster, but a grown idea skips the dry run.
Recommendation: Becomes a full run, marked in the option.
Result: Answered in U-009.

### T-010 Asked when the dry run comes back to the user
Step: question
Did: Asked a design question about dry-run guesses.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: The dry run still lists guesses after fixes. When should it come back to you?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. After 2 rounds (Recommended): Two fix-and-rerun rounds alone. Guesses still left are asked
     to you as questions. Bounded agent time. My judgment; no note gives a number.
  2. Loop until clean: It keeps fixing from the notes and rerunning, and asks you only what the
     notes cannot answer. Can run long.
  3. Ask after every round: Every guess it cannot fix from notes comes to you at once. Most
     round trips.
Recommendation: After 2 rounds, marked in the option.
Result: Answered in U-010.

### T-011 The user answered the design questions
Step: answer
Did: Recorded the answers. Two new notes.
Result: U-008 to U-010. N-013 and N-014.

### T-012 Asked again about a label for small ideas
Step: question
Did: Asked the user to settle the label after their first answer was a question.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: What did you mean for small ideas: should there be a 'tiny' label at all?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. No label, holes drive it (Recommended): One process. Few holes means one question round and
     a short spec. The dry run always runs and ends in one pass if it finds no hole. Replaces
     requirements 11 and 12. Follows your second answer.
  2. Tiny = more fills than holes: After recon, count settled facts and open holes. More settled
     than open means tiny: one interview, lint only, no dry run.
  3. Tiny = 4 or fewer holes: My earlier proposal: a fixed line at one question round. Keeps
     requirements 11 and 12 as approved.
Recommendation: No label, holes drive it, marked in the option.
Result: Answered in U-011.

### T-013 The user answered
Step: answer
Did: Recorded the answer. Dropped the tiny label.
Result: U-011.

### T-014 Wrote design.md and the hole list
Step: write
Did: Wrote design.md. Wrote the Holes section of notes.md from the session, after the interview
  and not before it.
Result: D-001 to D-008, C-001 to C-019, H-001 to H-011.

### T-015 Lint
Step: lint
Did: Ran spec_lint.py on the folder and fixed the errors it printed.
Result: Exit 0.

### T-016 Dry run, round 1
Step: dry run
Did: Gave a fresh agent product.md and design.md and asked what it had to guess.
Result: 14 guesses. Recorded as H-012 to H-025 and closed from notes or by an agent call. The
  spec was edited.

### T-017 Dry run, round 2
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 9 guesses. Recorded as H-026 to H-034 and closed the same way. The prompt was narrowed
  to guesses that change the build, and a fixed reply was added.

### T-018 Dry run, round 3
Step: dry run
Did: Gave a new fresh agent the edited files and the narrowed prompt.
Result: The reply was "No guesses".

### T-019 Hand-off of version 0.2.0
Step: hand-off
Did: Reported the result. Said that 17 of 34 holes were closed by the agent's own call, and that
  product.md had changed after approval.
Result: Two questions for the user.

### T-020 Asked whether the agent may close small holes
Step: question
Did: Asked the user to close H-035.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: [two-way] When code and web cannot close a hole and it is a small detail, may the
  agent close it itself?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. Yes, if cheap to undo (Recommended): Recorded as 'agent call' with what breaks if wrong,
     listed in the hand-off, not re-asked later. You are asked only where a wrong call is
     costly. My judgment; no note supports it.
  2. No, always ask: Every hole code and web cannot close comes to you. Nothing is decided
     without you; this run would have had 24 questions.
  3. Ask them as one list: Small holes come in one message with the agent's call on each; you
     reply only to the ones you disagree with.
Recommendation: Yes, if cheap to undo, marked in the option.
Result: Answered in U-013.

### T-021 Asked for approval of the changed product.md
Step: approval
Did: Asked for approval of 19 requirements.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: Do you approve the changed product spec (19 requirements, the three additions and two
  rewordings listed above)?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. Approved (Recommended): The additions stay. They follow from your answers in the design
     interview.
  2. Remove the extras: Drop what you did not ask for: continuing a spec on a second run, and
     re-asking assumed holes.
  3. Change something else: Tell me what; I fix product.md and show it again.
Recommendation: Approved, marked in the option.
Result: U-014.

### T-022 The user answered
Step: answer
Did: Recorded the answers. Marked the 17 holes as agent calls. Added R-020, D-009 and C-020.
Result: U-013 and U-014. N-015. H-035 closed.

### T-023 The user asked for sources
Step: answer
Did: Recorded the message. Moved notes.md into sources/, wrote inputs.md and the first form of
  this file.
Result: U-015. N-016. H-036 to H-038. R-021, R-022, D-010, C-021 to C-023.

### T-024 Lint after the sources change
Step: lint
Did: Ran spec_lint.py on the folder, and on seven broken copies of the example.
Result: Exit 0 on the folder. Each broken copy failed with its own code, SL001 and SL025 to
  SL030.

### T-025 Dry run, round 4
Step: dry run
Did: Gave a new fresh agent the changed product.md and design.md.
Result: 4 guesses about the lint. Recorded as H-039 to H-042 and closed from the lint code.

### T-026 Dry run, round 5
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 1 guess, about the order of approval and gate. Recorded as H-043 and closed by an agent
  call.

### T-027 Dry run, round 6
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 3 guesses about how the lint reads a line. Recorded as H-044 to H-046 and closed from
  the lint code. design.md now says the lint script defines any reading it does not spell out.

### T-028 Dry run, round 7
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 2 guesses about a second run on an existing folder. Recorded as H-047 and H-048 and
  closed by agent calls.

### T-029 Dry run, round 8
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 1 guess: the first lint run could not pass, because the lint required its own trajectory
  entry. Recorded as H-049. The lint got the option --final.

### T-030 Dry run, round 9
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: The reply was "No guesses".

### T-031 Final lint
Step: lint
Did: Ran spec_lint.py --final on the folder.
Result: Exit 0.

### T-032 Asked for approval at 22 requirements
Step: approval
Did: Asked for approval, and named that question texts were not saved.
Problem: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Question: [two-way] Do you approve the product spec at 22 requirements, with trajectory.md as
  one short entry per step (the question text and the options offered are not saved)?
How to decide: not shown as a separate part. This run used the 0.1 flow; the context was in the
  message above the question.
Options:
  1. Approved (Recommended): Stays as built. inputs.md already names the question each answer
     replies to, in one line.
  2. Save full questions too: Each question is stored whole in the trajectory: problem, options
     and recommendation. Sources get longer, but nothing asked is lost.
  3. Change something else: Tell me what; I fix the spec and the skill and show it again.
Recommendation: Approved, marked in the option.
Result: Answered in U-018.

### T-033 The user asked for whole questions
Step: answer
Did: Recorded the answer. Rebuilt this file from the session record so that each question has
  its own entry with the text and options the user saw. Until this point the file had one line
  per question round.
Result: U-018. N-017. H-050. R-022 reworded. SL031 added.

### T-034 Lint after the question change
Step: lint
Did: Ran spec_lint.py --final on the folder, and on a copy of the example with the Options of
  one question removed.
Result: Exit 0 on the folder. The copy failed with SL031.

### T-035 Dry run, round 10
Step: dry run
Did: Gave a new fresh agent the changed product.md and design.md.
Result: 1 guess, about which runs C-004 applies to. Recorded as H-051 and closed by an agent
  call.

### T-036 Dry run, round 11
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: The reply was "No guesses".

### T-037 Final lint
Step: lint
Did: Ran spec_lint.py --final on the folder.
Result: Exit 0.

### T-038 Recon for 0.4.0
Step: recon
Did: Recorded U-019 to U-022, with issue 1 as U-020. Read product.md, design.md, notes.md,
  inputs.md and the end of trajectory.md. Read spec_lint.py, templates.md and migrations.md on
  branch fix/retro-gaps, and the README. Ran the 0.4.0 lint on this folder. Used the dry runs on
  the example made earlier in the session. No web search: no outside fact is involved.
Result: N-018 to N-026.

### T-039 Listed the holes for 0.4.0
Step: holes
Did: Wrote nine holes. Four closed by notes, one by my own call, four need the user. Printed the
  idea check, the four titles and the count line.
Result: H-052 to H-060.

### T-040 Asked whether 0.3.0 specs may fail the new lint
Step: question
Did: Asked the user to close H-057.
Problem: Version 0.4.0 makes new lines required: Fails if, Precedent, Runs in, Change, goal ids,
  and a hole behind each assumption (N-019). A spec written by 0.3.0 fails the lint until it has
  them. This spec fails with 42 errors (N-025).
Question: Should specs written by 0.3.0 fail the 0.4.0 lint?
How to decide: Do you have 0.3.0 specs in use that must keep passing without edits?
Options:
  1. Yes, breaking change (Recommended): 0.4.0 fails them and the CHANGELOG says so. A second
     fast-spec run brings a spec up to date. The gaps of N-018 cannot pass unnoticed.
  2. Warn for one version: the new rules print warnings and exit 0 until 0.5.0. Old specs keep
     passing, and so does a new spec that skips the new lines.
Recommendation: Option 1. The project is before 1.0 and the only known 0.3.0 specs are in this
  repository (N-025). Warnings would let the gaps of N-018 through.
Result: asked

### T-041 Asked whether every spec must carry the new lines
Step: question
Did: Asked the user to close H-058.
Problem: Every spec now needs Fails if on each check, Precedent on each decision, a Runs in line
  and requirement ids on each goal (N-019). R-009 says spec length follows the idea. Precedent
  and Runs in accept "none, <reason>". For this spec the new lines add about 35 lines (N-025).
Question: Should the new lines be required in every spec, small ones too?
How to decide: Is one more line per check and decision a fair cost for a small idea, given that
  the gaps in N-018 came from what a spec left out?
Options:
  1. Always required (Recommended): as built. A small spec with 2 checks and 1 decision gains
     about 5 lines.
  2. Only on test and property checks: manual checks skip Fails if. Precedent and Runs in stay
     required.
  3. Only for migration and removal: feature specs keep the 0.3.0 shape. The gaps of N-018 can
     still hit a feature.
Recommendation: Option 1. The check that could not fail in N-018 was a test, but a manual check
  can also pass a wrong build, and "none, <reason>" keeps the cost low. Rests on N-018 and my
  judgment.
Result: asked

### T-042 Asked whether the dry run needs a round limit
Step: question
Did: Asked the user to close H-059.
Problem: The dry run repeats until a fresh agent replies "No guesses", with no round limit
  (D-005). On the example, three rounds with the 0.4.0 prompt gave 10, 6 and 6 guesses, each
  deeper into a made-up app. The old prompt also gave 6. The first run of this spec needed 11
  rounds (N-024).
Question: Should the dry run stop after a set number of rounds?
How to decide: Would you rather wait through more rounds, or be asked sooner about guesses that
  code and web keep failing to close?
Options:
  1. No limit, as today: keep D-005. In a real repository code closes most guesses; the example
     has no code.
  2. After 3 rounds, ask me (Recommended): guesses still open after round 3 go to you in one
     question round. Code and web are still tried first on each one.
  3. After 3 rounds, agent calls: the agent closes the rest itself with If wrong and lists them
     in the hand-off.
Recommendation: Option 2. N-024 shows rounds can keep finding new detail. You said to ask only
  when code and web fail (N-014); this keeps that order and bounds the wait.
Result: asked

### T-043 Asked where the quote check runs
Step: question
Did: Asked the user to close H-060.
Problem: Code notes now quote the line they cite. --verify-code reads each cited file from the
  folder the lint runs in and fails when the quote is not within 3 lines (N-022). Plain lint and
  --final read only the spec folder, so the example, whose code is made up, still passes. The
  gate runs both flags.
Question: Where should the quote check run?
How to decide: Is the lint ever run on a spec folder away from its code, such as the example or
  an old spec read later?
Options:
  1. Separate flag, gate runs it (Recommended): as built. --final alone keeps working on folders
     away from their code.
  2. Part of --final: one command at the gate. --final then fails on the example and on any spec
     read away from its code.
  3. Drop the quote check: stale code facts are left to the dry run, which cannot see the code.
Recommendation: Option 1. The example has no real code (N-024), and an old spec must still lint
  after its code moves (N-022).
Result: asked

### T-044 The user answered the four questions
Step: answer
Did: Recorded the answers to T-040, T-041, T-042 and T-043 and closed H-057 to H-060 with the
  user's words. The answer to H-059 raised H-061, closed by my own call from N-011.
Result: U-023 to U-026. H-061.

### T-045 Added a note on the answers and found four notes with no quote
Step: recon
Did: Added N-027 with the user's four answers and H-062, first closed by my own call. Ran the
  0.4.0 lint with --final and --verify-code: four code notes of the first run had no Quote. Their
  lines are at commit c4177c0 or in the host's tool schema, so each got "Quote: none" with that
  reason. On review, H-062 decides whether a run can end without "No guesses", which changes
  R-013 and is not cheap to undo, so I reopened it for the user and set its Phase to product.
Result: N-027. H-062 open. Quote lines on N-003, N-004, N-009, N-011.

### T-046 Asked whether a dry run follows the answers after round 3
Step: question
Did: Asked the user to close H-062.
Problem: You chose that guesses still open after 3 dry-run rounds go to you (U-025). R-013 says a
  run finishes only when a fresh agent reports no guesses. If no dry run follows your answers, a
  run can end without that reply. If one does, the rounds can go on. The first run of this spec
  needed 11 rounds (N-024).
Question: After you answer the guesses left at round 3, does one more dry run follow?
How to decide: Is "No guesses" from a fresh agent a must for every finished run, or is your answer
  to the leftover guesses enough?
Options:
  1. One final dry run (Recommended): after your answers, the spec is fixed and one fresh agent
     checks it. New guesses from that round go to you too, then the gate ends. "No guesses" is
     reached in most runs, and the run is bounded at 4 rounds.
  2. No more dry run: your answers end the gate, the hand-off says the dry run stopped at round
     3. Fastest, but a fix you asked for is never read by a fresh agent.
  3. Repeat until "No guesses": every 3 rounds, the leftover guesses go to you, with no upper
     bound. Keeps R-013 as it is; a long run asks you more than once.
Recommendation: Option 1. A fix made from your answers can still leave a guess, and one more
  round catches it; a bound keeps the wait known. Rests on N-024 and my judgment.
Result: asked

### T-047 The user chose a final dry run and asked for more review
Step: answer
Did: Recorded the answer to T-046 and closed H-062. Recorded two messages sent while I wrote the
  spec, asking for a self consistency check, a completeness check, an adversarial review and self
  reflection. They can mean a review of this run or a new part of the skill's gate, so I wrote
  H-063 for the user.
Result: U-027 to U-029. H-063.

### T-048 Asked whether the gate gains a review
Step: question
Did: Asked the user to close H-063.
Problem: You asked for a self consistency check, a completeness check, an adversarial review and
  self reflection (U-028, U-029). The gate today is the lint and a blind dry run that lists only
  guesses (N-009, N-023). The spec in issue 1 passed both and still had a goal with no requirement
  and a contradiction closed by inference (N-018). A blind dry run cannot see those: it reads only
  the two spec files, not the idea or the notes.
Question: Should these reviews be done only for this run, or become part of every run's gate?
How to decide: Do you want every fast-spec run to pay for one more fresh agent, in return for
  catching gaps between the spec, the idea and the notes?
Options:
  1. Both (Recommended): I run them on this spec now, and the spec adds a review step to the gate
     after the dry run: a fresh agent reads the spec and the sources and lists contradictions
     between them, stated goals or holes the spec drops, and the strongest attack on the design.
     Each finding becomes a hole. Marked not built yet.
  2. This run only: I run them on this spec now. The skill's gate does not change.
  3. Skill only: add the step to the spec, not built yet. This run's gate stays lint and dry run.
Recommendation: Option 1. The gaps of issue 1 sat between the spec and its sources, which the
  blind dry run never reads (N-018). Rests on N-018 and N-023.
Result: asked

### T-049 The user chose a review step for this run and for the skill
Step: answer
Did: Recorded the answer to T-048, closed H-063 and wrote N-028. The answer raised H-064, how
  often the review runs, which I closed with my own call.
Result: U-030. N-028. H-064.

### T-050 Wrote the 0.4.0 changes into product.md and design.md
Step: write
Did: product.md: Goals now end with requirement ids and a sixth goal covers issue 1; R-013 holds
  the round limit and the review; R-023 to R-033 added; Assumptions is None, its two facts moved
  to D-018 and the Runs in line. design.md: Approach paragraph for 0.4.0; Precedent on D-001 to
  D-010; D-005 rewritten for the round limit; D-011 to D-019 added; Interfaces gained the 0.4.0
  lines, codes SL032 to SL041, the new dry-run prompt, the review prompt and a How it runs line;
  four edge cases; Runs in; Fails if on C-001 to C-023; C-013 to C-015 changed; C-024 to C-036
  added; build order steps 8 to 13. Ran every new test check on a broken copy of this folder or
  of the example; C-032 first stated the wrong SL039 count and was fixed.
Result: lint "OK: 28 notes, 64 holes, 33 requirements, 19 decisions, 36 checks".

### T-051 The user approved both files
Step: approval
Did: Showed a summary of product.md and design.md and asked for approval of both, with the
  options "Approve both (Recommended)" and "Change something first".
Result: U-031, approved.

### T-052 Lint before the dry run
Step: lint
Did: Ran spec_lint.py --final --verify-code specs/fast-spec from the repository root.
Result: "OK: 28 notes, 64 holes, 33 requirements, 19 decisions, 36 checks", exit 0.

### T-053 Dry run, round 1
Step: dry run
Did: Gave a fresh sub-agent only product.md and design.md with the dry-run prompt from
  templates.md, word for word.
Result: 10 guesses: C-032 Expected contradicts itself; C-027 names no folder and no outside file;
  C-035 needs git and history; whether --final checks Quote; Raised by of a review finding that
  weakens a goal; what --final turns on; exit on a usage error; what manual checks need; which
  finished folder test checks use; C-016 misses a commit. The C-032 fix of T-050 had not been
  saved: the command that held it was refused. Wrote N-029 to N-032 from lint runs and code, and
  closed H-065 to H-074: four by notes, five by my own calls, none for the user.

### T-054 Asked for a Codex review
Step: recon
Did: The user asked for a Codex review (U-032). Ran it on the whole branch diff with the spec
  sources, 138 KB; it stopped at its 5.5 minute limit with no review. Started it again on the
  skill files, README, CHANGELOG and AGENTS.md only.
Result: first run: no review, timeout. Second run started.

### T-055 Codex review result
Step: recon
Did: Read the second Codex run, on the skill files, README, CHANGELOG and AGENTS.md. Tried each
  of its ten points on copies of the example.
Result: ten points, gate fail. Six held: an empty user quote, a blank inventory Command, a hit
  that names nothing, a non-ASCII Count that crashed the lint, an assumed product hole left out
  of Assumptions, a Precedent with any start. Four did not hold or are by design (N-033). The
  review did not cover examples/ or specs/.

### T-056 Fix the Codex points
Step: question
Did: Asked the user to close H-075.
Problem: Codex found six real lint bugs in 0.4.0. Two are P1: a contradiction closed by an empty
  quote passes, and a removal with a blank inventory passes. Fixing them changes spec_lint.py,
  which goes past a spec run.
Question: Codex found 6 real lint bugs in 0.4.0 (2 P1: empty user quote passes, blank inventory
  passes). Fix them now in spec_lint.py, with a broken-copy test each and the spec and
  templates updated?
How to decide: whether a spec that passes the gate should still let these through, against a
  larger change before commit.
Options:
  1. Fix the 6 real ones (Recommended): each rule tried on a broken copy first; the spec gains
     the rules.
  2. Only the two P1s: the other four recorded as not built yet.
  3. Record only, fix later: the findings go into the hand-off as open lint bugs.
Recommendation: Option 1, because the two P1s let through the gaps 0.4.0 was built to catch
  (N-033).
Result: asked

### T-057 Fix all six
Step: answer
Did: Recorded the answer to T-056 as U-033 and closed H-075. Changed spec_lint.py, templates.md,
  migrations.md, README.md and CHANGELOG.md, and moved four note Sources to their new lines.
Result: U-033. 38 broken-copy cases give the expected codes, 8 of them new. ruff passes.

### T-058 Dry run, round 2
Step: dry run
Did: Gave a new fresh sub-agent only product.md and design.md with the dry-run prompt, word for
  word.
Result: 8 guesses: where errors print and how they name an entry; which check C-008 empties;
  Raised by of a contradiction found at recon; whether approvals are questions; what the gate
  runs again after a requirement change; the idea and code of each manual check; a failed or
  off-format dry-run agent; how C-017 calls the lint and which names it searches. Wrote N-034
  to N-037 and closed H-076 to H-083: four by notes, four by my own calls.

### T-059 Dry run, round 3
Step: dry run
Did: Gave a new fresh sub-agent only product.md and design.md with the dry-run prompt, word for
  word.
Result: 9 guesses. Four close from code: the text of a chosen option and the new sentence of
  C-019 (N-038), the Precedent of an early-stop decision (N-039), and the order of lint errors
  (N-040): H-085, H-087, H-088, H-090. Under the round-3 rule the rest go to the user, not to
  my calls: manual checks whose run may hold no event (H-084, from four guesses), how a removal
  finds other repositories (H-086), and how the dry-run agent is kept blind (H-089).

### T-060 Manual checks must hold their event
Step: question
Did: Asked the user to close H-084.
Problem: C-005, C-006, C-012, C-014, C-019 and C-036 read only "a transcript of one run". A run
  with no question, no round-3 guess, no review finding or no assumed hole passes them, and a
  wrong build goes unseen.
Question: Must each manual check's Setup name a run that holds the event it checks?
How to decide: whether a reviewer's extra runs are worth a check that can always fail.
Options:
  1. Yes, name the event (Recommended): each Setup says what the run must hold, such as at least
     one question, a round-3 guess, a review finding or an assumed hole. More runs to set up.
  2. No, a check with no event is marked not applicable: fewer runs, but a wrong build can pass.
Recommendation: Option 1, because a check that can pass with nothing to check proves nothing;
  templates.md asks each check to name the wrong build it catches. This rests on judgment.
Result: asked

### T-061 How a removal finds other repositories
Step: question
Did: Asked the user to close H-086.
Problem: R-030 and migrations.md say to search every repository that builds, deploys, configures
  or calls the thing, but not how the run finds repositories outside the target (N-021). The
  gap in issue 1 was a repository nobody listed (N-018).
Question: How does a migration or removal run find the other repositories?
How to decide: whether one more question per migration run is worth not missing a repository.
Options:
  1. Ask the user, plus what the code names (Recommended): one recon question, "which other
     repositories build, deploy, configure or call it?", added to repositories the code points
     to. One question per run; the user may still miss one.
  2. Scan the folders beside the target repository: no question; finds only clones that sit
     there, and may read unrelated repositories.
  3. Only repositories the code names, in CI files, deploy scripts or URLs: no question; misses
     one that is not named.
Recommendation: Option 1, because in issue 1 the missed repository was not named in the code
  (N-018).
Result: asked

### T-062 Keeping the dry run blind
Step: question
Did: Asked the user to close H-089.
Problem: SKILL.md gives the fresh agent only product.md and design.md, but nothing tells it to
  read nothing else (N-041). A sub-agent with file tools can open sources/ or the code.
Question: How does the gate keep the dry-run agent from reading other files?
How to decide: whether to rely on an instruction any host can pass, or on the host's tools.
Options:
  1. Paths plus a read limit (Recommended): the agent gets the two paths and the line "Read only
     these two files and nothing else (no other files, no repository, no web)." before the
     prompt. Works on any host; relies on the agent obeying.
  2. Paste the two files into the prompt, with no paths: the agent does not know where the
     repository is; a large spec makes a long prompt.
  3. Leave it to the host: no change; the dry run may read the code and miss guesses.
Recommendation: Option 1, because this run used it in rounds 1 to 3 and each round found
  guesses (N-041).
Result: asked

### T-063 Round-3 answers
Step: answer
Did: Recorded the answers to T-060, T-061 and T-062 as U-034, U-035 and U-036, wrote N-042 and
  closed H-084, H-086 and H-089. Named the event in the Setup of C-005, C-006, C-012, C-014,
  C-019 and C-036. Added the repository question to migrations.md, D-015 and C-033, and the read
  limit to SKILL.md, templates.md, D-017 and the dry-run prompt. Fixed C-021, C-022, C-037 and
  D-007 from N-038 to N-040. No requirement text changed.
Result: U-034, U-035, U-036; N-042.

### T-064 Dry run, round 4, the last
Step: dry run
Did: Gave a new fresh sub-agent only the paths of product.md and design.md with the dry-run
  prompt of templates.md, word for word, its read-limit line first.
Result: 6 guesses, all closed from code: C-001 and the code note (N-043); which run of C-037's
  last copy counts (N-044); the state of the example the test checks need (N-045); where the
  second repository of C-033 is (N-042); the one-round limit on other hosts (N-046); C-002's
  Fails if (N-047). Closed H-091 to H-096 by notes; none went to the user. Round 4 is the last
  round under R-013, so the dry run ends here.

### T-065 Review of the spec with its sources
Step: dry run
Did: Gave a fresh sub-agent the paths of product.md, design.md and the three sources, with the
  review prompt of D-019 and a line that kept it to those five files. It ran once.
Result: 13 contradictions, 7 dropped goals or answers, and one attack (N-048). Opened H-097 to
  H-106. Closed from the files or by my own calls: H-100 (old records kept, idea line and N-001
  now quote U-001 as typed), H-101, H-102, H-103, H-104, H-105 (the issue-1 parts templates.md
  built now sit in R-006, R-025, R-026, R-027 and C-006, C-028) and H-106. Left for the user:
  H-097 (late fixes read by no fresh agent), H-098 (a contradiction with the option chosen in
  T-042) and H-099 (issue-1 parts not built).

### T-066 Late fixes and a fresh read
Step: question
Did: Asked the user to close H-097.
Problem: You chose a final dry run so that fixes are read by a fresh agent (T-046). My calls
  H-064 and H-080 mean fixes made from round-4 guesses and from the review are read by no fresh
  agent. In this run, 6 round-4 fixes and the review fixes are unread (N-048).
Question: After round 4 and the review, does a fresh agent read the final files?
How to decide: whether one more agent run per spec is worth a fresh read of the last fixes.
Options:
  1. One last blind dry run after the review (Recommended): its guesses go to you, then the
     gate ends. One more agent run per spec; R-013 changes.
  2. No, as now: the hand-off lists the fixes that no fresh agent read.
  3. Repeat the review and the dry run until both are clean: no cap; the cost has no bound.
Recommendation: Option 1, because it follows your reason for the final dry run (T-046) and
  keeps the cap.
Result: asked

### T-067 More than 4 guesses left at round 3
Step: question
Did: Asked the user to close H-098.
Problem: At round 3 you chose "After 3 rounds, ask me (Recommended)", whose text says leftover
  guesses go to you in one question round (T-042). My call H-061 made it rounds of up to the
  host's limit, 4 in Claude Code, because more than 4 do not fit one round.
Question: When more than 4 guesses are left at round 3 or 4, how are they asked?
How to decide: whether every guess stays your call, or a long list is cut to one round.
Options:
  1. Several rounds of up to 4 (Recommended): every guess gets a question.
  2. One round only: the 4 that matter most are asked; the rest are closed as assumed and listed
     in the hand-off.
Recommendation: Option 1, because you chose to be asked about every guess left at round 3
  (N-027). This rests on judgment.
Result: asked

### T-068 Parts of issue 1 not built
Step: question
Did: Asked the user to close H-099.
Problem: Issue 1 asked for three things 0.4.0 does not build: a re-check of Precedent lines by
  --verify-code (gap 2), the owner of a new config step outside a migration (gap 8), and a map
  from each goal in the idea to a requirement and a check (gap 1). The review's strongest attack:
  a goal dropped from the spec still passes the gate, because the review step that reads the
  idea is not built yet (N-048).
Question: Build these now, or record them as not built yet?
How to decide: whether to close the strongest attack before this branch is committed.
Options:
  1. Build the review step now, record the other two as not built yet (Recommended): the review
     (D-019) goes into SKILL.md and templates.md and covers gap 1.
  2. Build all three now: also a Precedent quote check in the lint and an owner line for config
     steps. The largest change.
  3. Record all three as not built yet: the hand-off lists them.
Recommendation: Option 1, because the review closes the attack the review itself found
  (N-048), and the other two are smaller.
Result: asked

### T-069 Answer to T-066
Step: answer
Did: Recorded the reply in U-037 and closed H-097.
Result: U-037, "One last blind dry run (Recommended)". N-053.

### T-070 Answer to T-067
Step: answer
Did: Recorded the reply in U-038 and closed H-098.
Result: U-038, "Rounds of up to 4 (Recommended)". N-053.

### T-071 Answer to T-068
Step: answer
Did: Recorded the reply in U-039 and closed H-099.
Result: U-039, "Build all three now". N-053.

### T-072 Precedent check built as a file and line check
Step: write
Did: Added SL042 to spec_lint.py: under --verify-code, a Precedent that starts with path:line
  must name a file in the current folder and a line within it. `none,` and `at commit <sha>`
  are skipped. Ran 5 broken copies of this spec and the 38 earlier cases: 43 pass. The two
  example cases under --verify-code now also report one SL042, as they report SL041, because
  the example cites files of a repository that is not here.
Result: The user asked whether an adversarial Codex review was done (U-040): no; one short
  Codex review of the lint and docs ran before this build. SL042 checks less than the option
  the user chose ("a Precedent quote check", T-068): opened H-107. The round cap (D-005) was not
  among the three parts the user chose, and the gate text changes with it: opened H-108.

### T-073 The Precedent check against the option chosen
Step: question
Did: Asked the user to close H-107.
Problem: You chose "Build all three now", whose text says "a Precedent quote check in the lint"
  (T-068). What I built, SL042, checks only that the Precedent's file exists and has that line.
  A Precedent whose code moved within the file still passes. A Precedent has no quoted line to
  compare, unlike a code note (N-048).
Question: How does --verify-code check a Precedent?
How to decide: whether a stale Precedent must fail, at the cost of one more line per decision.
Options:
  1. A quote line, checked like code notes (Recommended): each Precedent that cites a path:line
     gets a `Precedent quote:` line copied from that file, or `none, <reason>` for a file in
     another repository. --verify-code checks it within 3 lines. Every spec adds a line per
     decision; 0.4.0 is already a breaking change.
  2. File and line exist, as built: no new line; moved code within a file still passes.
Recommendation: Option 1, because it is what you chose and it catches what gap 2 of issue 1
  found. This rests on the notes (N-018, N-048).
Result: asked

### T-074 The round cap in the gate text
Step: question
Did: Asked the user to close H-108.
Problem: The round cap you chose at round 3, at most 4 dry-run rounds (D-005, N-027), is in the
  spec but not in SKILL.md. Putting in the review step and the last blind dry run rewrites the
  same gate paragraph. Left out, SKILL.md says "repeat until No guesses" while R-013 says the
  dry run ends at round 4.
Question: Build the round cap into SKILL.md now?
How to decide: whether the gate text should match R-013 in this change.
Options:
  1. Yes, in the same gate text (Recommended): about 3 lines of SKILL.md, which has 6 to spare.
  2. No, record it as not built yet: SKILL.md and R-013 disagree until a later change.
Recommendation: Option 1, because it is the same paragraph and you already chose the cap
  (N-027). This rests on the notes.
Result: asked

### T-075 Answer to T-073
Step: answer
Did: Recorded the reply in U-041 and closed H-107.
Result: U-041, "Quote line, like notes (Recommended)". N-054.

### T-076 Answer to T-074
Step: answer
Did: Recorded the reply in U-042 and closed H-108.
Result: U-042, "Yes, same gate text (Recommended)". N-054.

### T-077 Build of the three parts of issue 1 and the round cap
Step: write
Did: Made SL042 a quote check (N-058): `Precedent quote:` under each path:line Precedent,
  checked under --verify-code like a code note's Quote. Added quotes to the 14 path:line
  Precedents of this spec, copied from the cited commit, and to D-003 of the example. Added to
  SKILL.md the 4-round cap, the review and the last blind dry run (N-055, N-056), and to
  templates.md the review prompt (N-057), the Precedent quote rule and who does a config step
  (N-059). Updated migrations.md, README.md, CHANGELOG.md and the lint's docstring. Brought
  D-005, D-014, D-017, D-019, the Approach, Edge cases, Interfaces, C-013, C-028 and C-036 in
  step, added C-038 and build order step 15. Changed R-013, R-026 and R-028. Opened and closed
  H-109 and H-110 by my own calls.
Result: SKILL.md has 148 lines. ruff passes. 48 lint cases pass, 10 of them for SL042. The lint
  passes this spec with --final --verify-code: 59 notes, 110 holes, 33 requirements, 19
  decisions, 38 checks.

### T-078 Approval of seven changed requirements
Step: approval
Did: Showed the change to R-006, R-013, R-025, R-026, R-027, R-028 and R-032, each in one line,
  and asked for approval.
Result: U-043, "Approve all (Recommended)".

### T-079 Final lint
Step: lint
Did: Ran from the repository root: `spec_lint.py --final --verify-code specs/fast-spec`, ruff on
  the lint, `sh -n install.sh`, and the lint with and without `--final` on examples/rate-limit.
Result: OK: 59 notes, 110 holes, 33 requirements, 19 decisions, 38 checks. ruff: All checks
  passed. The example: OK. The 48 broken-copy cases passed on the lint as it is now, before only
  its docstring changed; their script was lost with the scratch folder and was not run again.

### T-080 Hand-off
Step: hand-off
Did: Printed the paths and the summary. The user asked to merge (U-045) before the adversarial
  Codex pass and the last blind dry run of H-097 ran on this spec.
Result: Not done in this run: the last blind dry run on the final files, and an adversarial
  Codex pass; the one Codex review read the lint and docs, not specs/ or examples/. Agent
  calls in this continuation: H-100 to H-104, H-106, H-109, H-110. No assumptions. The review's
  strongest attack, a dropped goal that still passes the gate, is now met only by the review
  step, which no script checks.

### T-081 Check of the spec against the implementation
Step: dry run
Did: After PR 2 was merged, gave a fresh sub-agent the spec and the implementation files and
  asked for every disagreement, tested on broken copies. Also compared lint codes and both
  prompts by script.
Result: The lint, its codes and both prompts agree with the spec. The text disagrees: README
  claims and snippets, the old-commit form of Quote none in templates.md, SKILL.md step 2 on a
  contradiction found at recon, the upgrade path of R-032, six spec details absent from the
  skill, four skill rules absent from the spec, and small spec slips. Opened H-111.

### T-082 Which side changes
Step: question
Did: Asked the user to close H-111.
Problem: The lint matches the spec; README, templates.md, SKILL.md step 2 and the spec text do
  not (T-081).
Question: Spec vs implementation: the lint matches exactly, but README, templates, SKILL.md step 2
  and the spec text have mismatches. Fix before tagging v0.4.0?
How to decide: whether the first tag should carry the known mismatches.
Options:
  1. Fix all, then release (Recommended): one follow-up PR fixes the docs, brings the spec up
     to the skill, puts the upgrade path in SKILL.md and CHANGELOG, and moves the six spec-only
     details into templates.md. Merge it, then tag.
  2. Fix clear ones, then release: the docs and spec text only.
  3. Release now, fix later: tag e68abeb now and fix in 0.4.1.
Recommendation: Option 1, because the tag is the first and the fixes are text only.
Result: asked

### T-083 Answer to T-082
Step: answer
Did: Recorded the reply in U-050 and closed H-111. The user asked whether this is 0.4.1
  (U-051): yes, because main has served 0.4.0 since PR 2 and a plugin install may update only
  when the version changes. v0.4.0 is tagged on e68abeb and v0.4.1 on this fix.
Result: U-050, "Fix all, then release (Recommended)".

### T-084 Alignment fixes for 0.4.1
Step: write
Did: README: the trajectory claim, the three snippets, the one-round lines, the recommendation
  line. templates.md: Quote none at an older commit, the web part of a contradiction hole and of
  a host with no web access, no Precedent from the spec's own build, when a dry-run reply passes,
  a failed agent, the hand-off of round-3 and round-4 guesses. SKILL.md: the upgrade path, a
  contradiction found at recon, the host's own question limit; 149 lines. design.md: the open
  state, the Change line position, SL014, SL035, heading levels, C-032, four skill rules as edge
  cases. Version 0.4.1 in the plugin files, SKILL.md and the lint. No requirement text changed.
Result: N-060 to N-066.
