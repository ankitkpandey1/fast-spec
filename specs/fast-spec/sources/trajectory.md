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
