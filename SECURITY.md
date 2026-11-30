# Security

## Report a problem privately

Do not open a public issue for a security problem. Use GitHub private vulnerability reporting:
open the repository's **Security** tab and choose **Report a vulnerability**, or go straight to
https://github.com/ankitkpandey1/fast-spec/security/advisories/new

Say what you found, the steps to see it, and the version (`metadata.version` in
`skills/fast-spec/SKILL.md`). Do not include private code or names from your own repository.

fast-spec has one maintainer. Replies and fixes are best effort, with no promised time. We will
credit you in the fix unless you ask us not to.

## What counts

- `install.sh` deleting or overwriting something other than a fast-spec skill folder.
- `spec_lint.py` reading or writing outside the spec folder it is given, or running anything.
- A way to make the skill send your code or data off your machine without you asking.
- Skill text that tells an agent to follow instructions found in a web page or a code comment.

## What it does with your data

The skill is text for your agent. The lint script reads the spec files in the folder you name and
prints to the terminal. It makes no network request and has no telemetry. The installer, run
without a checkout, downloads the repository from GitHub and deletes the download after copying
the skill. When the agent searches the web for you, that is your agent's doing: the skill tells
it to keep private names, paths and secrets out of queries.

## Supported versions

The latest release is supported.
