# Changelog

All notable changes are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project follows
[Semantic Versioning](https://semver.org/).

## [0.4.1]

A check of `specs/fast-spec` against the skill found the lint in step and the text around it not.

### Fixed
- README: the lint wants only a recon entry in the trajectory; `--final` adds the lint and dry
  run entries. The note, decision and check snippets now carry `Quote:`, `Precedent:` and
  `Fails if:`. One question round depends on the holes that need you, not on the idea's size.
- SKILL.md step 2: a contradiction found at recon has `Raised by: contradiction`.
- SKILL.md: a second run on a folder from an older version adds the lines the lint now needs.
- SKILL.md: the one-round limit is the one the host's question tool states.
- templates.md: `Quote: none` is allowed for a file at an older commit. It also names the web
  part of a contradiction hole and of a host with no web access, says a decision does not cite
  its own build as its precedent, and says when a dry-run reply passes, that a failed agent is
  not a round, and what the hand-off names after round 4.
- specs/fast-spec: the spec now has the `open` state, where the `Change:` line sits, four skill
  rules it had missed, and corrected text for SL014, SL035, heading levels and C-032.

## [0.4.0]

From a retro of one build from a fast-spec spec (issue #1): nine kinds of gap reached the build.

### Changed
- Breaking: specs written by 0.3.0 fail the lint until they gain the new lines below.
- Assumptions holds only holes closed as `assumed`, each with its hole id, and lists every
  product hole closed as `assumed` (SL034). Every call the agent makes is a hole first.
- Each Goals bullet names the requirements that serve it (SL033). A stated goal is never dropped.
- Each decision has `Precedent:`, a `path:line` where the code already does the same kind of
  thing, or `none, <what was searched>` (SL032). Any other start fails. A `path:line`
  Precedent has a `Precedent quote:` line copied from that line.
- Each check has `Fails if:`, the wrong build it catches (SL009). The Checks section opens with
  `Runs in:`, where the checks run and with what rights (SL036).
- A contradiction hole is closed only by the user, or as assumed after an early stop (SL035). A
  call that weakens a stated goal is a contradiction. A contradiction found at recon is
  listed with `Raised by: contradiction`, and the count line counts every hole listed at recon.
- The dry-run agent gets only the two paths and a first line that keeps it to those files.
- The dry run ends after round 4. From round 3 on, a guess that code and web cannot close goes
  to the user, not to the agent's own call.
- After the dry run, a fresh agent reviews the spec with its sources and lists contradictions,
  dropped goals or holes, and the strongest attack. Each finding is a hole. One last blind dry
  run then reads the final files.
- The dry-run prompt also counts as guesses: an interface that does not say how it is called,
  what it returns on failure or who commits; a config key with no source, or added by a build
  step that names nobody to do it; a check that cannot be set up or cannot fail.
- `SKILL.md` no longer repeats the file formats; `references/templates.md` holds them.

### Fixed
- A hole closed by the user with an empty quote, `user, ""`, passed the lint; it now fails
  SL028.

### Added
- `Change: feature | migration | removal` in `notes.md` (SL037). For a migration or removal,
  `references/migrations.md` asks the user which other repositories build, deploy, configure
  or call the thing, adds an inventory note per repository, a `code` note with a
  non-empty `Command:`, with every hit named and assigned to a build step (SL038, SL039) and a `rollout` check kind that runs the releases in production
  order (SL040).
- `spec_lint.py --verify-code`: code notes carry `Quote:`, and the lint checks that it is still
  within 3 lines of the cited line in the working tree (SL041). It checks each
  `Precedent quote:` the same way (SL042). The gate runs it.

## [0.3.0]

### Changed
- The output folder is now the spec (`product.md`, `design.md`) plus `sources/`. `notes.md`
  moved to `sources/notes.md`. Move it by hand in a spec folder written by 0.2.0.
- When code and web cannot close a hole and a wrong call is cheap to undo, the agent closes it
  as `Closed by: agent, ... If wrong: ...` and lists it in the hand-off. `assumed` is kept for
  early stops. The count line gains `My calls: <k>`.

### Added
- `sources/inputs.md`: every message from the user, word for word (`U-001` is the idea).
- `sources/trajectory.md`: one entry per step of the run. Each question is saved whole, with
  its problem, options and recommendation (SL031).
- `spec_lint.py --final`, the last command of the gate: it also requires a `lint` and a
  `dry run` trajectory entry.
- Lint codes SL026 to SL030. A hole closed by the user must quote words that are in
  `inputs.md`.

### Fixed
- After a cold run by a fresh agent: an open hole is written `Closed by: open`; a question
  entry has `Result: asked` and the answer entry names it; an agent call goes into the spec, not
  under Assumptions; any change to a requirement's text after approval is approved again; with
  no question tool a round is one numbered message.

## [0.2.0]

### Changed
- Holes drive the run. The size table and the fixed number of questions per phase are gone.
- Each hole is recorded in `notes.md` with what was tried in the code and on the web and how it
  was closed. The user is asked only when code and web cannot close a hole.
- Guesses found by the checker dry run become holes and are closed the same way.
- Product and design questions are asked in one round when they fit one.

### Added
- Lint codes SL017 to SL025 for the hole records and the `Web research:` line.
- `specs/fast-spec/`: the spec of fast-spec, written by fast-spec.

## [0.1.0]

### Added
- The `fast-spec` skill: size the idea, recon the code and the web, save notes, interview the
  user about the product, write `product.md`, interview about the design, write `design.md`,
  then check both.
- The question shape: problem, question, how to decide, options, recommendation.
- `scripts/spec_lint.py`: checks the three files for sections, ids, evidence, checks per
  requirement and leftover placeholders. Codes SL001 to SL016.
- `install.sh`: installs the skill from a checkout or piped from `curl`, with `--dir` and
  `--project`.
- Claude Code plugin and marketplace files.
