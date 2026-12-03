# Trajectory: rate-limit

### T-001 Read the request path and the cache code
Step: recon
Did: Read the auth middleware, the cache module, the settings module and the test fixtures.
  Searched the web for how fixed-window and sliding-window limits behave at the window edge.
Result: N-001 to N-006.

### T-002 Listed the holes
Step: holes
Did: Wrote six holes. Two were closed by notes and two by my own calls. Printed the idea check
  and the count line.
Result: H-001 to H-006. Two need the user.

### T-003 Asked whether the limit is per key or per customer
Step: question
Did: Asked the user to close H-001.
Problem: Today any client can send as many requests as it likes. One client that sends a lot
  slows down the others (N-004). The auth middleware knows the API key of each request (N-001),
  but a customer can own several keys (N-004).
Question: Should the limit apply to each API key or to each customer?
How to decide: Do customers share one budget across their keys, or does each key stand for a
  separate app?
Options:
  1. Per key. Each key has its own count. A customer with three keys can send three times as
     much.
  2. Per customer. All keys of a customer share one count. We must look up the owner on every
     request.
Recommendation: Option 1. The notes show the key is known on every request and the owner is not
  (N-001).
Result: asked

### T-004 Asked what the default limit is
Step: question
Did: Asked the user to close H-002.
Problem: No limit exists today, so there is no number to keep (N-001). A fixed window of one
  minute is the simplest to explain to clients (N-003).
Question: What should the default limit be for a key with no override?
How to decide: What is the highest request rate of a well-behaved client today?
Options:
  1. 100 per minute. Above normal use for most clients; a noisy client is stopped quickly.
  2. 1000 per minute. Almost never hit; protects only against runaway loops.
Recommendation: Option 1. My judgment, no note supports it.
Result: asked

### T-005 The user answered
Step: answer
Did: Recorded the answers to T-003 and T-004 and closed the two holes with the user's words.
Result: U-002 and U-003.

### T-006 Wrote the spec
Step: write
Did: Wrote product.md and design.md.
Result: 3 requirements, 3 decisions, 5 checks.

### T-007 The user approved both files
Step: approval
Did: Showed a short summary of both files.
Result: U-004.

### T-008 Lint
Step: lint
Did: Ran spec_lint.py on the folder.
Result: Exit 0.

### T-009 Checker dry run
Step: dry run
Did: Gave a fresh agent product.md and design.md with the dry-run prompt.
Result: The reply was "No guesses".

### T-010 Hand-off
Step: hand-off
Did: Printed the paths and the summary, with the two agent calls (H-005, H-006). Wrote no
  product code.
Result: The run ended.
