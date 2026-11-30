# Trajectory: rate-limit

### T-001 Read the request path and the cache code
Step: recon
Did: Read the auth middleware and the cache module. Searched the web for how fixed-window and
  sliding-window limits behave at the window edge.
Result: N-001 to N-004.

### T-002 Listed the holes
Step: holes
Did: Wrote four holes. Two were closed by notes. Printed the idea check and the count line.
Result: H-001 to H-004. Two need the user.

### T-003 Asked two questions in one round
Step: question
Did: Asked whether the limit is per key or per customer, and what the default limit is.
Result: Two questions, each in the five-part shape.

### T-004 The user answered
Step: answer
Did: Recorded the answers and closed the two holes with the user's words.
Result: U-002 and U-003.

### T-005 Wrote the spec
Step: write
Did: Wrote product.md and design.md.
Result: 3 requirements, 3 decisions, 5 checks.

### T-006 The user approved both files
Step: approval
Did: Showed a short summary of both files.
Result: U-004.

### T-007 Lint
Step: lint
Did: Ran spec_lint.py on the folder.
Result: Exit 0.

### T-008 Checker dry run
Step: dry run
Did: Gave a fresh agent product.md and design.md with the dry-run prompt.
Result: The reply was "No guesses".

### T-009 Hand-off
Step: hand-off
Did: Printed the paths and the summary. Wrote no product code.
Result: The run ended.
