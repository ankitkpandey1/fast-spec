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

### U-019 Asked to check the issues and propose fixes
In reply to: start of the 0.4.0 work
> check issues and tell me what do u propose for fixes?

### U-020 Issue 1, the retro, filed by the user on GitHub
In reply to: read while answering U-019
> ## Retro: spec vs build on a two-release service-retirement migration
>
> A fast-spec run produced a spec (17 requirements, 10 decisions, 19 checks) that passed `spec_lint.py --final` and a clean dry run. The core design held during the build. These 9 classes of gap still reached the build, review or rollout. Each one says what happened, which step should have caught it, and a proposed change.
>
> ### 1. A goal stated in the idea got no requirement, and a conflict with it was closed by inference
> The idea said "zero downtime". The spec had no requirement or check for it. A downtime window between deploy and data copy was recorded as an Assumption. Its evidence was an unrelated user quote ("simple change").
> **Proposal:** at hand-off, every goal word in the idea (U-001) maps to at least one R and one C, and the lint checks this. Any assumption that weakens a stated goal is a contradiction hole that only the user can close.
>
> ### 2. Code facts go stale, and names are not checked against their mechanism
> A decision relied on a branch of a function that had already been deleted. An interface named a registry key that the registry does not use (it registers by class name).
> **Proposal:** before hand-off, re-verify every code citation in Decisions and Interfaces at the base branch head (quote match). For each exact name in Interfaces, cite the line that consumes it.
>
> ### 3. The design does not say how the code runs in this codebase
> Raw SQL was specified, but not how it executes: the house ORM session has no default bind. Error paths (what a failed create returns) and transaction ownership (flush vs commit) were left open. A "refuse X" decision missed a call path that reached X through a default argument.
> **Proposal:** each interface gets "runs through", "on failure" and "commits" lines. Each refusal lists the call sites that reach it, defaults included.
>
> ### 4. A check's setup was not buildable, and one check could not fail
> The check setup needed CREATE DATABASE, which the test role does not have. It also assumed an empty table that other tests share. A "this release changes nothing at runtime" check was a test that passes with the change reverted.
> **Proposal:** recon records the test environment's capabilities (role privileges, shared fixtures). The dry run asks, for each check, whether its setup can be built there and which wrong build makes it fail. A "nothing changes" requirement gets a diff or review check, not a test.
>
> ### 5. The removal inventory was incomplete
> For a retire/remove spec, 4 references (a caller queuing a removed task, a script, a test patching a removed method, a doc runbook) were missed.
> **Proposal:** a removal spec includes a command-generated inventory note (grep plus count). The build order assigns every hit, and the lint fails on unassigned ones.
>
> ### 6. A decision did not follow the house pattern
> The first design ran a data migration inline. The repo's pattern is an online script that submits an idempotent async task. The user had to correct it.
> **Proposal:** each decision cites an exemplar `path:line` of how the codebase already does the same kind of thing, or says "no precedent".
>
> ### 7. No rollout check for a migration spec
> Every check was unit-level. Nothing proved code-before-schema order, a rolling restart with mixed versions, or the admin flow end to end on a real server.
> **Proposal:** when the idea is a migration or rollout, require at least one manual or e2e check that runs the release sequence in prod order on a box, with a downtime probe.
>
> ### 8. Config keys the design invented exist in no environment
> The design read settings from a new config section. No environment had it, because the values lived only in the retired service's own config. The second release would have failed every create.
> **Proposal:** for every config key the design reads, a note names its source in each environment (prod, dev boxes, k8s/feature, local). If a key is new, the build order includes the config step and its owner.
>
> ### 9. A deploying repo was missed
> The spec covered one infrastructure repo. A second (k8s helm charts, feature-server workflow, local dev) also deploys the service and names the retired component in 31 files.
> **Proposal:** recon lists every repo that builds, deploys or configures the service, with a grep count each. The spec states which ones change and in which release.

### U-021 Fix it
In reply to: the proposed fixes for issue 1
> fix it, advise via fable

### U-022 Run fast-spec on itself for 0.4.0
In reply to: the report on the 0.4.0 changes on branch fix/retro-gaps
> what was issue first? and use ask user question and run fast spec on this itsefl?

### U-023 0.3.0 specs and the new lint
In reply to: Should specs written by 0.3.0 fail the 0.4.0 lint?
> Yes, breaking change (Recommended)

### U-024 The new lines in every spec
In reply to: Should the new lines be required in every spec, small ones too?
> Always required (Recommended)

### U-025 A round limit for the dry run
In reply to: Should the dry run stop after a set number of rounds?
> After 3 rounds, ask me (Recommended)

### U-026 Where the quote check runs
In reply to: Where should the quote check run?
> Separate flag, gate runs it (Recommended)

### U-027 A dry run after the answers at round 3
In reply to: After you answer the guesses left at round 3, does one more dry run follow?
> One final dry run (Recommended)

### U-028 Asked for a self consistency check
In reply to: none, sent while the spec was being written
> also self consistency check?

### U-029 Asked for completeness, adversarial review and self reflection
In reply to: none, sent while the spec was being written
> completetionless? adverisial review self reflection?

### U-030 A review step in the gate
In reply to: Should the consistency, completeness and adversarial reviews be done only for this run, or become part of every run's gate?
> Both (Recommended)

### U-031 Approval of both files
In reply to: Do you approve product.md and design.md as summarised, so the gate (lint, dry run of up to 4 rounds, review, final lint) can run?
> Approve both (Recommended)

### U-032 Asked for a Codex review
In reply to: none, sent while the dry run ran
> get codex review

### U-033 Fix the lint bugs Codex found
In reply to: Codex found 6 real lint bugs in 0.4.0 (2 P1: empty user quote passes, blank inventory passes). Fix them now in spec_lint.py, with a broken-copy test each and the spec and templates updated?
> Fix the 6 real ones (Recommended)

### U-034 Manual checks hold their event
In reply to: H-084: Must each manual check's Setup name a run that holds the event it checks (at least one question, a round-3 guess, a review finding, an assumed hole)?
> Yes, name the event (Recommended)

### U-035 How other repositories are found
In reply to: H-086: How does a migration or removal run find the other repositories that build, deploy, configure or call the thing?
> Ask user + code names (Recommended)

### U-036 How the dry run stays blind
In reply to: H-089: How does the gate keep the dry-run agent from reading files other than product.md and design.md?
> Paths + read limit (Recommended)

### U-037 Late fixes read by a fresh agent
In reply to: H-097: After round 4 and the review, does a fresh agent read the final files?
> One last blind dry run (Recommended)

### U-038 Guesses left at round 3 or 4
In reply to: H-098: When more than 4 guesses are left at round 3 or 4, how are they asked?
> Rounds of up to 4 (Recommended)

### U-039 Parts of issue 1 not built
In reply to: H-099: Issue #1 parts not built (Precedent re-check, config-step owner, goal-to-check map; a dropped goal still passes the gate). Build now or record as not built yet?
> Build all three now

### U-040 Question about the Codex review
In reply to: none, sent while the build of H-099 ran
> is codex review brutual done?

### U-041 Precedent check
In reply to: H-107: How does --verify-code check a Precedent?
> Quote line, like notes (Recommended)

### U-042 Round cap in SKILL.md
In reply to: H-108: Build the round cap (D-005, max 4 dry-run rounds) into SKILL.md now?
> Yes, same gate text (Recommended)

### U-043 Approval of the changed requirements
In reply to: Approve the changed text of R-006, R-013, R-025, R-026, R-027, R-028 and R-032 in specs/fast-spec/product.md?
> Approve all (Recommended)

### U-044 Question about the pull request
In reply to: none, sent after the approval
> is all pr done and merged?

### U-045 Merge
In reply to: the answer that nothing was committed and four steps were left
> get pr merged

### U-046 Question about the merge
In reply to: none, sent after the hand-off
> is pr merged?

### U-047 Ask to publish
In reply to: none, sent after the answer that PR 2 was merged
> can u publish it too?

### U-048 Kind of publish
In reply to: 0.4.0 is already live for users: install.sh downloads main, and the plugin marketplace reads main. The repo has no tags or GitHub releases yet. What should "publish" mean here?
> GitHub release v0.4.0 (Recommended)

### U-049 Ask to check the spec against the implementation
In reply to: none, sent while the release was being prepared
> and veirfy if all impl and spec are algined

### U-050 Fix the mismatches before the tag
In reply to: Spec vs implementation: the lint matches exactly, but README, templates, SKILL.md step 2 and the spec text have mismatches. Fix before tagging v0.4.0?
> Fix all, then release (Recommended)

### U-051 Question about the version
In reply to: none, sent while the fixes were made
> and this goes to 0.4.1?
