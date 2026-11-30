# Changelog

All notable changes are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project follows
[Semantic Versioning](https://semver.org/).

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

### Clarified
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
