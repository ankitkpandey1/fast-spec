# Notes: fast-spec

Idea (user's words): "if I have idea, i can call fast-spec. it checks idea, recons code, do web research as needed, make notes of all these then based on evidence and my spec and aforementioned work, it interviews me to clarify any doubts, then draft a spec (this is product spec), just my intention but clear cut, and then second phase is design spec which ask me design related questions on approaching this so that a verifier or checker can be build easily"

Web research: yes

### N-001 The user wants every question to carry context, a way to decide, options and a recommendation
Source: user, first message of the build session
Kind: user
"it always offers recommendations and whatever questions it ask it gives full context of problem
first, then question along with how should i decide it and then options in simple technical
english"

### N-002 The user wants the budget and other limits to adapt
Source: user, message asking for this dogfood run
Kind: user
"budget and all must be adaptive". The user did not say what drives the adaptation or what
"and all" covers.

### N-003 The current skill uses a fixed table for question budget and spec length
Source: skills/fast-spec/SKILL.md:37 at commit c4177c0
Kind: code
Step 0 picks small, medium or large. The table at lines 42 to 44 fixes 3, 6 or 10 questions per
phase and caps requirements and decisions. Line 46 says leftover doubts become assumptions when
the budget is spent. This is the part N-002 rejects.

### N-004 The current skill already has a rule for when a question is worth asking
Source: skills/fast-spec/SKILL.md:21 at commit c4177c0
Kind: code
Rule 3: ask only if a different answer would change what is built or how it is checked. A stop
rule can be built from this rule alone, with no fixed number.

### N-005 spec-kit caps clarifying questions at 5 and skips low-value ones
Source: https://github.com/github/spec-kit
Kind: web
Its clarify step marks ten categories Clear, Partial or Missing, asks at most 5 questions per
session, and skips a question if the answer would not change implementation or validation. The
cap is fixed and does not depend on the size of the feature.

### N-006 superpowers brainstorming has no cap and asks only what changes the build
Source: https://github.com/obra/superpowers
Kind: web
It asks one question at a time, only if the answer would change what gets built. Otherwise it
states its call with a reason. It replays its understanding at intervals.

### N-007 Anthropic's guidance stops the interview on sufficiency, not on a count
Source: https://code.claude.com/docs/en/best-practices
Kind: web
The suggested prompt is "Interview me until you could write the spec, then write it". The stop
condition is that the answers add up to a spec.

### N-008 Fixed spec workflows were reported as too heavy for small work
Source: https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
Kind: web
A small bug became 4 user stories with 16 acceptance criteria in one tool, and another produced
many files that were tedious to review. Spec size that does not follow task size is the most
reported failure.

### N-009 The current gate is a lint plus a checker dry run
Source: skills/fast-spec/SKILL.md:71 at commit c4177c0
Kind: code
The lint has 16 error codes. The dry run at line 73 gives only the two spec files to a fresh
agent and asks what it had to guess. The run ends only when lint passes, the dry run lists no
guesses, and Open questions is None.

### N-010 The user wants the spec to be general and usable by anyone
Source: user, answer to the checker question in the build session
Kind: user
"it is general not tied up with my work or anywork, spec is plain document with full details so
anyone can build or use"

### N-011 The host question tool takes at most 4 questions per call with at most 4 options each
Source: AskUserQuestion tool schema in the session that ran this spec
Kind: code
Batches are limited by the host. The skill already says "up to the host's limit" at
skills/fast-spec/SKILL.md:25 at commit c4177c0.

### N-012 The user ruled out tests and CI for this repository
Source: user, build session
Kind: user
"no need to add tests" and "no ci either". Checks in this spec that need automation are run by
hand or by an agent, not by a test suite in the repository.

### N-013 The user wants holes, not a size label, to drive the run
Source: user, design interview of this run
Kind: user
"that's point of interview, clear doubts (if more doubts that means either condadiction or more
holes), either way spec should help user to close holes, that's whole point". The user then
chose "No label, holes drive it" over a tiny label.

### N-014 The user wants code and web tried before any question, and proof that they were tried
Source: user, design interview of this run
Kind: user
"this can be more intelligent, check code, check web, if they cant close it then only ask. this
also means what if it doesnt do code recon or check web?"

### N-015 The user allows the agent to close small holes that are cheap to undo
Source: user, question after the dogfood run
Kind: user
Asked whether the agent may close a small hole itself when code and web cannot, the user chose
"Yes, if cheap to undo". The option said such a hole is recorded with what breaks if wrong,
listed in the hand-off and not asked again.

### N-016 The user wants the run to keep its trajectory and sources
Source: user, message during the dogfood run
Kind: user
The user said: "it must track trajectory so we have output spec and sources (which has all
inputs from users, tracjector and notes)". The output is two groups: the spec, and the sources
with the user's inputs, the path of the run and the notes.

### N-017 The user wants every question kept whole
Source: user, answer to the approval question for version 0.3.0
Kind: user
Offered one short trajectory entry per step, the user chose "Save full questions too": each
question is stored whole in the trajectory, with its problem, options and recommendation.

## Holes

### H-001 What decides how many questions an interview has
Phase: product
Raised by: recon
Tried: code: skills/fast-spec/SKILL.md size table and rule 3 (N-003, N-004); web: spec-kit clarify, superpowers brainstorming, Anthropic best practices (N-005, N-006, N-007)
Closed by: user, "Open doubts decide"

### H-002 What else adapts besides the question count
Phase: product
Raised by: recon
Tried: code: skills/fast-spec/SKILL.md step 0 caps (N-003); web: reports of heavy specs on small work (N-008)
Closed by: user, "Spec length, Recon and research depth, Number of interviews, Gate strictness"

### H-003 What happens when the user stops the interview while holes remain
Phase: product
Raised by: recon
Tried: code: skills/fast-spec/SKILL.md:46 turns leftovers into assumptions (N-003); web: none, no source found on early stop in the tools surveyed
Closed by: user, "Finish with marked guesses"

### H-004 Where the hole list is kept
Phase: design
Raised by: recon
Tried: code: skills/fast-spec/references/templates.md has no place for it; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-014

### H-005 How the run records whether the web was searched
Phase: design
Raised by: recon
Tried: code: skills/fast-spec/references/templates.md has no such line; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-014

### H-006 How the user says to stop early
Phase: design
Raised by: recon
Tried: code: skills/fast-spec/SKILL.md has no stop phrase; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, the user may say "enough" at any time and the count line says so. If wrong: users who do not read the count line never learn they can stop.

### H-007 How a leftover hole is written as an assumption
Phase: design
Raised by: recon
Tried: code: skills/fast-spec/references/templates.md Assumptions is free text; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, the call followed by an If wrong clause. If wrong: builders cannot tell a risky assumption from a safe one.

### H-008 What counts as a tiny idea
Phase: design
Raised by: recon
Tried: code: skills/fast-spec/SKILL.md size table (N-003), host limit of 4 questions (N-011); web: none, the answer is a choice inside this spec, not an outside fact
Closed by: user, "more holes then fills?"

### H-009 What happens when a run that started small raises more holes
Phase: design
Raised by: recon
Tried: code: skills/fast-spec/SKILL.md has no rule; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: user, "that's point of interview, clear doubts (if more doubts that means either condadiction or more holes), either way spec should help user to close holes, that's whole point"

### H-010 When a dry run that keeps finding guesses returns to the user
Phase: design
Raised by: recon
Tried: code: skills/fast-spec/SKILL.md:73 loops with no limit (N-009); web: none, no surveyed tool has a dry run
Closed by: user, "this can be more intelligent, check code, check web, if they cant close it then only ask. this also means what if it doesnt do code recon or check web?"

### H-011 Whether there is a label for small ideas at all
Phase: design
Raised by: answer to H-008
Tried: code: skills/fast-spec/SKILL.md size table (N-003); web: none, the answer is a choice inside this spec, not an outside fact
Closed by: user, "No label, holes drive it"

### H-012 Whether contradiction holes are exempt from the two-part Tried rule
Phase: design
Raised by: dry run
Tried: code: design.md D-002 and D-006; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-014

### H-013 Whether the hole titles are shown or only the count
Phase: design
Raised by: dry run
Tried: code: product.md R-003, design.md D-003; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, titles of the holes that need the user are shown, then the count line. If wrong: the user sees a longer message before the first question.

### H-014 Whether the stop sentence is printed when no hole needs the user
Phase: design
Raised by: dry run
Tried: code: design.md D-003 and Edge cases; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, it is always printed. If wrong: a harmless extra sentence.

### H-015 Which holes the three numbers of the count line count
Phase: design
Raised by: dry run
Tried: code: design.md D-003, C-003; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, the holes raised by recon, split into closed by a note and the rest. If wrong: the count cannot be checked from notes.md.

### H-016 What the limit of one question round is in Claude Code and when the count is taken
Phase: design
Raised by: dry run
Tried: code: host question tool schema (N-011); web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-011

### H-017 Whether the gate still applies after an early stop
Phase: design
Raised by: dry run
Tried: code: product.md R-013, R-014; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, the dry run still runs and a guess nobody can close becomes an assumption. If wrong: early-stop runs take longer than the user wants.

### H-018 Whether approval is asked after an early stop
Phase: design
Raised by: dry run
Tried: code: product.md R-007, R-014; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, no approval is asked. If wrong: a spec the user never confirmed is handed off.

### H-019 Whether holes closed by a note also need both Tried parts
Phase: design
Raised by: dry run
Tried: code: product.md R-012; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-014

### H-020 Whether the lint checks Setup, Action and Expected of a check
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py SL009 already checks them (N-009); web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-009

### H-021 What the existing lint contract is
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py codes SL001 to SL016 (N-009); web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-009

### H-022 What the idea check prints when it finds nothing
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md step 1 says only to report a problem; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, it always prints one Idea check line. If wrong: one extra line per run.

### H-023 Which note a question cites when the repository is empty
Phase: design
Raised by: dry run
Tried: code: product.md R-006; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, a code note saying the repository is empty and a user note quoting the idea always exist. If wrong: the question shape check fails on empty repositories.

### H-024 Whether one question can close two holes
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md rule 4 says one issue per question; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, one question closes exactly one hole and a follow-up is a new hole. If wrong: the question count check does not hold.

### H-025 Whether continuing an existing spec folder is a requirement
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md start step already says to continue and not overwrite; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, yes, added as R-019 with its own check. If wrong: one requirement the user did not ask for.

### H-026 What the placeholder rule of the lint matches
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py PLACEHOLDERS and TRAILING_ETC (N-009); web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-009

### H-027 Whether the lint judges the reason after none or no
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py TRIED_PARTS and WEB_RESEARCH accept any text; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, any non-empty text passes. If wrong: an agent can write an empty excuse and pass the lint.

### H-028 Whether the Web research line is compared with the web parts of holes
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py has no such comparison; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, no comparison; the line says whether any search was made. If wrong: the line and the holes can disagree unnoticed.

### H-029 What shape the lint requires of notes.md
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py check_notes and check_holes (N-009); web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-009

### H-030 How the dry-run reply shows that there are no guesses
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md gate step had no fixed reply; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, the prompt asks for the two words No guesses and the gate agent reads the reply. If wrong: a reply with small remarks is read as a pass.

### H-031 How a design hole closed by assumption passes the decision rules of the lint
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py SL011 and SL012 need Evidence and Rejected; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, it is a full decision whose Evidence names the early stop and the hole. If wrong: assumed decisions look as settled as real ones.

### H-032 Whether a hole closed as assumed is asked again in a later run
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md start step did not say; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-013

### H-033 How the slug is chosen
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md start step says the agent picks it; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, the agent derives it, prints it, and the user may rename it. If wrong: two runs on one idea land in two folders.

### H-034 Whether the no-fixed-size check can be automatic
Phase: design
Raised by: dry run
Tried: code: a search for small, medium and large also hits ordinary prose in README.md; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, it is a manual check that also reads README.md. If wrong: a size rule could return unnoticed.

### H-035 Whether the agent may close a hole by its own call
Phase: product
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md allowed an assumption only after an early stop; web: none, this is the user's intent
Closed by: user, "Yes, if cheap to undo"

### H-036 Where the user's inputs and the path of the run are kept
Phase: design
Raised by: answer to H-035
Tried: code: skills/fast-spec/references/templates.md had only notes.md; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: user, "it must track trajectory so we have output spec and sources (which has all inputs from users, tracjector and notes)"

### H-037 What one trajectory entry holds and when it is written
Phase: design
Raised by: answer to H-036
Tried: code: skills/fast-spec/SKILL.md names the steps of a run; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, one entry per step with Step, Did and Result, appended when the step ends. If wrong: a reader wants more or less detail; the entry format changes and the spec files do not.

### H-038 Whether the host's session transcript is saved as the trajectory
Phase: design
Raised by: answer to H-036
Tried: code: skills/fast-spec/SKILL.md supports hosts with no transcript file (N-010); web: none, the answer is a choice inside this spec, not an outside fact
Closed by: note N-010

### H-039 Which files and ids the undefined-id rules scan
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py check_references and its three callers; web: none, the answer is in the lint script
Closed by: note N-009

### H-040 How the quote of a user-closed hole is read
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py USER_QUOTE and check_user_quotes; web: none, the answer is in the lint script
Closed by: note N-009

### H-041 How the placeholder words are matched
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py PLACEHOLDERS; web: none, the answer is in the lint script
Closed by: note N-009

### H-042 What the idea line of notes.md looks like
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/references/templates.md, the notes template; web: none, the answer is in the lint script
Closed by: note N-009

### H-043 Whether the gate runs before or after the user's approval
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md puts approval in step 3 and the gate in step 5; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, the gate runs after approval and a changed requirement is approved again. If wrong: the user approves once more than needed; the step order in SKILL.md changes and no requirement does.

### H-044 How Tried is split when a part holds a semicolon
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py TRIED_PARTS; web: none, the answer is in the lint script
Closed by: note N-009

### H-045 Whether the hole named in Raised by must exist
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py RAISED_BY and check_hole; web: none, the answer is in the lint script
Closed by: note N-009

### H-046 Which values of the Web research line pass
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py WEB_RESEARCH; web: none, the answer is in the lint script
Closed by: note N-009

### H-047 What the count line counts in a second run
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md defined the count line for a first run only; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, it counts only the holes open or new at the start of that run. If wrong: the printed numbers differ in a second run; one sentence in SKILL.md changes.

### H-048 What happens to the copied assumption when an assumed hole is answered later
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/SKILL.md said only that the Closed by line is replaced; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, the copy in the spec is rewritten to match the answer. If wrong: a stale assumption stays in the spec until someone removes it by hand.

### H-049 How the first lint run can pass when the trajectory has no lint entry yet
Phase: design
Raised by: dry run
Tried: code: skills/fast-spec/scripts/spec_lint.py required recon, lint and dry run entries on every run; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, only recon is required by default and a last run with --final requires all three. If wrong: the gate order changes; one option in the lint and one line in SKILL.md change.

### H-050 How much of each question the trajectory keeps
Phase: product
Raised by: answer to H-036
Tried: code: skills/fast-spec/references/templates.md kept one line per question step; web: none, this is the user's intent
Closed by: user, "Save full questions too"

### H-051 Which runs the question-count check applies to
Phase: design
Raised by: dry run
Tried: code: specs/fast-spec/design.md C-004 named any finished run; web: none, the answer is a choice inside this spec, not an outside fact
Closed by: agent, only a first run with no early stop. If wrong: the check is run on fewer cases; one Setup line changes.
