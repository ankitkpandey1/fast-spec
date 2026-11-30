# Inputs: fast-spec

This file holds the idea and every later message that shaped the spec. Messages from the session
that built the first version and concern only the repository (licence, tests, CI, commit author)
are left out.

### U-001 The idea
In reply to: start
> i want to create a new oss skill fast-spec in my repo (private first oss once prod ready) idea
> is simple, if I have idea, i can call fast-spec it checks idea, recons code, do web research as
> needed, make notes of all these then based on evidence and my spec and aforementioned work, it
> interviews me to clarify any doubts, then draft a spec (this is product spec), just my intention
> but clear cut, and then second phase is design spec which ask me design related questions on
> approaching this so that a vefifier or checker can be build easily, removes ambilidy, code
> related issues can be settled easily. it always offers recommendations and whatever uqestions it
> ask it gives full context of problme first, then question along with how should i decide it and
> then options in simple techincal english overall end result is clear cut spec which can be
> easily coded by any agent, easily verifier can be build, design level holes handled. so on so
> fort, do web research as needed.

### U-002 The spec is general
In reply to: whether the spec is tied to one tool or one kind of work
> it is general not tied up with my work or anywork, spec is plain document with full details so
> anyone can build or use

### U-003 Run it on itself, and make it adaptive
In reply to: the first version of the skill
> run real interview on claude session, and verify. budget and all must be adaptive, and u do
> dogfood, on this idea itself recursive

### U-004 What decides the number of questions
In reply to: What should decide how many questions fast-spec asks in an interview?
> Open doubts decide (Recommended)

### U-005 What else adapts
In reply to: Besides the question count, which of these should also adapt to the idea?
> Spec length, Recon and research depth, Number of interviews, Gate strictness

### U-006 Stopping early
In reply to: You say 'enough' while doubts remain. What should fast-spec do?
> Finish with marked guesses (Recommended)

### U-007 Approval of the product spec
In reply to: Is this product spec for fast-spec right, so the design questions can start?
> Approved (Recommended)

### U-008 When an answer raises new doubts
In reply to: What should make an idea count as tiny?
> more holes then fills?

### U-009 New doubts, in full
In reply to: A run started as tiny, then answers raised more doubts. What should happen?
> that's point of interview, clear doubts (if more doubts that means either condadiction or more
> holes), either way spec should help user to close holes, that's whole point

### U-010 Guesses found by the dry run
In reply to: The dry run still lists guesses after fixes. When should it come back to you?
> this can be more intelligent, check code, check web, if they cant close it then only ask. this
> also means what if it doesnt do code recon or check web?

### U-011 A label for small ideas
In reply to: What did you mean for small ideas: should there be a 'tiny' label at all?
> No label, holes drive it (Recommended)

### U-012 Was it run on itself
In reply to: the report on version 0.2.0
> btw had u done dog food in it?

### U-013 Small holes the agent may close
In reply to: When code and web cannot close a hole and it is a small detail, may the agent close it itself?
> Yes, if cheap to undo (Recommended)

### U-014 Approval of the changed product spec
In reply to: Do you approve the changed product spec (19 requirements)?
> Approved (Recommended)

### U-015 Keep the trajectory and the sources
In reply to: sent while the agent-call change was being written
> and it must track trajectory so we have output spec and sources (which has all inputs from
> users, tracjector and notes)

### U-016 Progress check
In reply to: sent while the sources folder was being written
> done?

### U-017 Progress check
In reply to: the note that version 0.3.0 was pushed and a dry run was still running
> all done?

### U-018 How much of each question is kept
In reply to: Do you approve the product spec at 22 requirements, with trajectory.md as one short entry per step?
> Save full questions too
