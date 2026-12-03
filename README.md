# fast-spec: turn an idea into a spec that any agent can code from

[![Licence](https://img.shields.io/badge/licence-Apache--2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](skills/fast-spec/scripts/spec_lint.py)

**An agent skill that interviews you.** Give it an idea. It checks the idea, reads your code,
searches the web when it needs outside facts, and saves what it found as notes. Then it asks you
questions, each with the full context, a way to decide and a recommendation. It writes a product
spec first, then a design spec, and checks both.

- **Recon before questions.** It reads the code and the web first. It never asks what it can
  look up.
- **Every question has one shape.** Problem, question, how to decide, options, recommendation.
  The recommendation says whether it rests on the notes or on judgment.
- **Two phases.** Product spec: your intent only. Design spec: approach, interfaces, edge cases,
  limits, and how each requirement will be checked.
- **Built to be checked.** Every requirement maps to a named check with setup, action,
  expected result and the wrong build it catches. Every goal maps to requirements. A script
  lints the spec, and a fresh agent tries to outline the checker from the spec alone and lists
  what it had to guess.
- **Migrations and removals get more.** An inventory of every reference made by a command, each
  one assigned to a build step, and a check that runs the releases in production order.
- **Holes decide the length.** It lists the holes in the idea, closes what it can from code and
  the web, and asks you only the rest. No fixed number of questions. A small idea is short
  because it has few holes.
- **Sources are kept.** Beside the spec it saves everything you said word for word, every step
  of the run with each question whole, and the notes. A reader can see how the spec was reached.
- **Plain files.** Markdown in your repository. Anyone can build from them. No lock-in, no
  service, no model beyond your own agent.

## Install

macOS and Linux:

    curl -LsSf https://raw.githubusercontent.com/ankitkpandey1/fast-spec/main/install.sh | sh

That copies the skill to `~/.claude/skills/fast-spec`. Options: `--dir PATH` to choose the
folder, `--project` to install into `./.claude/skills/fast-spec`, `-h` for help. From a clone,
`sh install.sh` does the same with the local files.

In Claude Code you can use the plugin instead:

    /plugin marketplace add ankitkpandey1/fast-spec
    /plugin install fast-spec@fast-spec

Or copy the folder `skills/fast-spec` into your agent's skills directory by hand.

It needs only Python 3.10 or newer, for the lint script. No packages to install.

## Quick start

Open your agent in the repository you want to change and say:

    fast-spec add a rate limit per API key

The agent reads the code, saves notes, lists the holes in the idea and asks you about the ones
it could not close itself. When the product spec is written it shows you a summary and waits
for your approval before it starts on the design. If the holes that need you fit one question
round, product and design are asked together.
At the end `specs/<slug>/` holds the spec and its sources, and the lint has passed.

To check a spec by hand:

    python3 ~/.claude/skills/fast-spec/scripts/spec_lint.py specs/rate-limit

## Why

Agents code from what you tell them. A one-line idea leaves a hundred small choices to the
agent, and each wrong guess costs a review. Long specs written by an agent alone are worse: they
are slow to read, and they hide guesses behind confident prose.

fast-spec moves the guesses to the front. It reads what it can, asks only what a different answer
would change, and writes down each answer in your words. The second phase settles the design
choices a checker needs: exact names, limits, failure behaviour, and what "done" looks like as
something you can observe.

## What you get

A spec and its sources, in `specs/<slug>/` of your repository.

**`sources/inputs.md`**: everything you said during the run, word for word, starting with the
idea.

**`sources/trajectory.md`**: what the run did, step by step: what it read and searched, every
question it asked with its options and recommendation, what it wrote, and what the lint and the dry run said.

**`sources/notes.md`**: what the agent found, with a source for every note, and every hole in the idea
with what was tried and how it was closed.

    ### N-002 Redis is already a dependency and is shared by all API workers
    Source: src/api/cache.py:12
    Kind: code
    Quote: `def get_redis() -> Redis:`

    ### H-002 What the default limit is
    Phase: product
    Raised by: recon
    Tried: code: searched src/api for an existing limit or config key, none found; web: none, the
      right number depends on this product's traffic
    Closed by: user, "100 per minute is fine to start."

**`product.md`**: your intent. Problem, Users, Goals, Non-goals, Requirements, Assumptions,
Decisions log, Open questions.

    ### R-001 Over-limit requests are rejected
    When a key has used its limit in the current window, the next request with that key gets
    HTTP 429 and a `Retry-After` header with the wait in whole seconds (N-003).

**`design.md`**: how it will be built and how each requirement will be checked. Approach,
Decisions, Interfaces, Edge cases, Checks, Build order, Open questions.

    ### D-002 Fail open when Redis is down
    Chosen: If Redis raises an error, the request is allowed and an error is logged.
    Rejected: Fail closed (return 503), because a cache outage would take the whole API down.
    Evidence: N-002; the limiter protects fairness, not security.
    Precedent: none, searched src/api for code that catches a Redis error and found none.
    Revisit when: The limit is used to protect a paid quota.

    ### C-001 Request over the limit gets 429
    Covers: R-001
    Kind: test
    Setup: A key with an override of 3. Redis is empty.
    Action: Send 4 requests with that key within one second.
    Expected: Requests 1 to 3 return 200. Request 4 returns 429 with a `Retry-After` header
      that is an integer between 1 and 60.
    Fails if: the limit is off by one, or the 429 has no `Retry-After` header.

A complete small example (rate limit per API key) is in
[`examples/rate-limit/`](https://github.com/ankitkpandey1/fast-spec/tree/main/examples/rate-limit). It passes the lint.

**A question looks like this.**

> **Problem.** The limiter keeps its counts in Redis (N-002). If Redis is down, it cannot count.
>
> **Question.** What should a request do when the count cannot be read?
>
> **How to decide.** Is the limit there for fairness, or to protect something that costs money?
>
> **Options.**
> 1. Allow the request and log an error. An outage does not take the API down. A noisy client is
>    not limited during the outage.
> 2. Reject with 503. The limit always holds. An outage takes the whole API down.
>
> **Recommendation.** Option 1, because you said the goal is fairness between clients (N-004).

## How it runs

| Step | What happens |
|---|---|
| 1 | Recon: read the code, search the web only if the idea needs an outside fact, save notes with sources. |
| 2 | List the holes: every point where the idea is silent or contradicts itself and the answer would change the build or the check. Each hole records what was tried in code and on the web. You see the holes that need you and a count before the first question. |
| 3 | Interview: one question per hole that code and web could not close. If they fit one question round, product and design are asked together. Otherwise product first, you approve `product.md`, then design. Small details that are cheap to undo the agent decides itself and lists in the hand-off. New holes and contradictions raised by your answers join the list. |
| 4 | Write `product.md` and `design.md`. No cap and no minimum on length. |
| 5 | Gate: `spec_lint.py` passes. A fresh agent that reads only the two specs lists its guesses about how to build the checker, for at most 4 rounds. A second fresh agent reads the spec with its sources and lists contradictions, dropped goals and the strongest attack. One last blind dry run reads the final files. Each guess or finding becomes a hole and is closed the same way: code, web, then you. |
| 6 | Hand off: the paths of the spec and the sources, and a short summary. It never writes product code. |

Say "enough" at any time. The open holes are written as assumptions that say what breaks if
they are wrong, and the gate still runs.

What the lint checks: the sections and their order, ids that are used but not defined, a
requirement with no check, a goal with no requirement, an assumption that is not an assumed
hole or an assumed product hole missing from Assumptions, a check with no Covers, Kind, Setup, Action, Expected or Fails if, checks with no
`Runs in` line, a decision with no Evidence, Rejected or Precedent, a note with no Source, a
hole with no record of what was tried or how it was closed, a contradiction not closed by you,
a user quote that is empty or not in `inputs.md`, a trajectory with no recon entry (with `--final`, also no lint or dry run entry), a
saved question with a part missing, leftover placeholders, and Open questions that is not
`None`. For a migration or removal it also wants an inventory with every hit assigned and a
rollout check. With `--verify-code` it checks that each quote of a code note or a decision's
Precedent is still in the file it cites. `spec_lint.py --help` lists every code.

## Use it from an agent

- **Claude Code.** Install with the one-line command or the plugin above, then say
  `fast-spec <your idea>`, "spec this idea" or "write a spec".
- **Any other agent that reads Agent Skills.** Copy `skills/fast-spec` into its skills directory
  and ask for a spec in the same words.
- **Question tool.** The skill uses the host's question tool if it has one. Otherwise it asks in
  plain text and stops until you answer.
- **Sub-agents.** If the host can start them, recon, web research and the checker dry run go to
  them. If not, the agent does them in the main session.

The skill is text. It does not need the lint script to run, but the finish gate uses it.

## How it compares

Taken from each tool's own documentation as read in a 2026 survey. These tools change, so check
their pages. Several are broader than fast-spec: they also plan tasks and drive the build.
fast-spec stops at the spec.

| Tool | How it asks | Files | Checking |
|---|---|---|---|
| fast-spec | Recon first, then one issue per question with context, how to decide, options and a recommendation tied to notes. No fixed number of questions: the holes decide. | product spec, design spec, and a sources folder: your inputs, the trajectory of the run, notes | Every requirement mapped to a named check. Script lint. A fresh agent outlines the checker and lists its guesses. Another reviews the spec against its sources. |
| [spec-kit](https://github.com/github/spec-kit) | A clarify step asks up to 5 questions, one at a time, each with a recommended option. Skips questions that would not change the build. | spec, plan, research, data model, tasks and more | Checklists as "unit tests" for the spec. A read-only analyze step reports duplication, ambiguity and coverage gaps. |
| [Kiro](https://kiro.dev/docs/specs/) | No structured interview. You describe the feature, then review and comment on each document. | requirements, design, tasks | Not covered here. |
| [superpowers brainstorming](https://github.com/obra/superpowers) | Reads the code first. One question at a time, only if the answer changes what is built. | one design doc, then a plan | A fresh agent reads the doc and its questions are sorted into answered, the agent's call, or the human's. |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Only its explore step asks questions. No count or format is documented. | proposal, specs, design, tasks | Requirements use WHEN and THEN scenarios. |

A [write-up of the spec-kit and Kiro workflows](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
found them verbose for small changes. fast-spec lets the holes in the idea set the length for that reason.

## FAQ

**Does my code leave my machine?** fast-spec itself sends nothing anywhere: it is text for your
agent, plus a lint script that reads the local spec folder and, with `--verify-code`, the
local files the notes and decisions cite. Your agent talks to its own model, as
usual. If the agent searches the web, the skill tells it to keep private names, paths and
secrets out of the queries.

**Does it write code?** No. It stops after the spec. Start a fresh session and give the agent
`specs/<slug>/` to build from.

**What if my idea is small?** Then it has few holes. If the ones that need you fit one question
round, you get one short round and a short spec.

**What if I do not want to be asked?** Say "enough" at any time. The agent closes each open hole
as an assumption that says what breaks if it is wrong, and lists them in the hand-off. The spec
gets weaker where it guesses.

**What does the lint not check?** Whether the spec is right. It checks the shape and that every
id points at something. It checks that each hole has a record of what was tried, not that the
search really happened. The dry run in step 5 is what finds guesses a checker would need, and the review finds a goal
the spec dropped.

**Which agents does it work in?** Claude Code is the tested route. The skill is plain Markdown
in the Agent Skills layout, so other agents that read it can use it.

**How do I remove it?** Delete the folder `~/.claude/skills/fast-spec`, or run
`/plugin uninstall fast-spec@fast-spec`.

## Feedback

Problems with the skill (a confusing question, a spec too long or too thin, a wrong lint result,
an idea) go to
[GitHub issues](https://github.com/ankitkpandey1/fast-spec/issues/new/choose). Leave out your
idea, code, paths, names and URLs. Security problems never go in a public issue: see
[`SECURITY.md`](https://github.com/ankitkpandey1/fast-spec/blob/main/SECURITY.md).

## Contributing

Read [`CONTRIBUTING.md`](https://github.com/ankitkpandey1/fast-spec/blob/main/CONTRIBUTING.md).
Agents working on this repository read
[`AGENTS.md`](https://github.com/ankitkpandey1/fast-spec/blob/main/AGENTS.md).

## Licence

Apache-2.0. See [`LICENSE`](https://github.com/ankitkpandey1/fast-spec/blob/main/LICENSE).
