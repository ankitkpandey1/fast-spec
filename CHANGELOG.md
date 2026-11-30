# Changelog

All notable changes are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project follows
[Semantic Versioning](https://semver.org/).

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
