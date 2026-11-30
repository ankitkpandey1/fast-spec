# Trajectory: fast-spec

### T-001 Read the first version of the skill and reused the web notes
Step: recon
Did: Read SKILL.md, templates.md, question-format.md and spec_lint.py at commit c4177c0. Reused
  the web research on other spec tools made before the first version was written.
Result: N-001 to N-012.

### T-002 Asked three product questions
Step: question
Did: Asked what decides the number of questions, what else adapts, and what happens on an early
  stop. This run used the 0.1 flow: no hole list, idea check line or count line was printed
  first.
Result: Three questions in one round.

### T-003 The user answered the product questions
Step: answer
Did: Recorded the answers.
Result: U-004 to U-006. H-001 to H-003 closed.

### T-004 Wrote product.md
Step: write
Did: Wrote product.md with 16 requirements and showed a summary.
Result: R-001 to R-016.

### T-005 The user approved product.md
Step: approval
Did: Asked for approval of the summary.
Result: U-007.

### T-006 Asked the design questions
Step: question
Did: Asked about new doubts raised by answers, dry-run guesses, and a label for small ideas. The
  first question was asked twice because the first answer was itself a question.
Result: Four questions over two rounds.

### T-007 The user answered the design questions
Step: answer
Did: Recorded the answers. Two new notes.
Result: U-008 to U-011. N-013 and N-014. H-008, H-009, H-011 closed by the user.

### T-008 Wrote design.md and the hole list
Step: write
Did: Wrote design.md. Wrote the Holes section of notes.md from the session, after the interview
  and not before it.
Result: D-001 to D-008, C-001 to C-019, H-001 to H-011.

### T-009 Lint
Step: lint
Did: Ran spec_lint.py on the folder and fixed the errors it printed.
Result: Exit 0.

### T-010 Dry run, round 1
Step: dry run
Did: Gave a fresh agent product.md and design.md and asked what it had to guess.
Result: 14 guesses. Recorded as H-012 to H-025 and closed from notes or by an agent call. The
  spec was edited.

### T-011 Dry run, round 2
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 9 guesses. Recorded as H-026 to H-034 and closed the same way. The prompt was narrowed
  to guesses that change the build, and a fixed reply was added.

### T-012 Dry run, round 3
Step: dry run
Did: Gave a new fresh agent the edited files and the narrowed prompt.
Result: The reply was "No guesses".

### T-013 Hand-off of version 0.2.0
Step: hand-off
Did: Reported the result. Said that 17 of 34 holes were closed by the agent's own call, and that
  product.md had changed after approval.
Result: Two questions for the user.

### T-014 Asked about agent calls and re-approval
Step: question
Did: Asked whether the agent may close small holes itself, and for approval of the changed
  product.md.
Result: Two questions in one round.

### T-015 The user answered
Step: answer
Did: Recorded the answers. Marked the 17 holes as agent calls. Added R-020, D-009 and C-020.
Result: U-013 and U-014. N-015. H-035 closed.

### T-016 The user asked for sources
Step: answer
Did: Recorded the message. Moved notes.md into sources/, wrote inputs.md and this file. Entries
  T-001 to T-015 were written at this point from the session, not when each step ended.
Result: U-015. N-016. H-036 to H-038. R-021, R-022, D-010, C-021 to C-023.

### T-017 Lint after the sources change
Step: lint
Did: Ran spec_lint.py on the folder, and on seven broken copies of the example.
Result: Exit 0 on the folder. Each broken copy failed with its own code, SL001 and SL025 to SL030.

### T-018 Dry run, round 4
Step: dry run
Did: Gave a new fresh agent the changed product.md and design.md.
Result: 4 guesses about the lint. Recorded as H-039 to H-042 and closed from the lint code. The
  Interfaces section of design.md was edited.

### T-019 Dry run, round 5
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 1 guess, about the order of approval and gate. Recorded as H-043 and closed by an agent
  call. One edge case was added to design.md.

### T-020 Dry run, round 6
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 3 guesses about how the lint reads a line. Recorded as H-044 to H-046 and closed from the
  lint code. design.md now says the lint script defines any reading it does not spell out.

### T-021 Dry run, round 7
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 2 guesses about a second run on an existing folder. Recorded as H-047 and H-048 and
  closed by agent calls. Two edge cases were added to design.md.

### T-022 Dry run, round 8
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: 1 guess: the first lint run could not pass, because the lint required its own trajectory
  entry. Recorded as H-049. The lint got the option --final, and design.md states the gate order.

### T-023 Dry run, round 9
Step: dry run
Did: Gave a new fresh agent the edited files.
Result: The reply was "No guesses".

### T-024 Final lint
Step: lint
Did: Ran spec_lint.py --final on the folder.
Result: Exit 0.
