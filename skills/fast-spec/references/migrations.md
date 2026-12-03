# Migrations and removals

Read this when `notes.md` says `Change: migration` or `Change: removal`. These runs miss things
a feature run does not: a caller nobody listed, a repository that also deploys the thing, a
setting that lives only in the part being retired, a release order nobody tried.

## Recon adds

1. **Every repository that builds, deploys, configures or calls the thing.** Search beyond the
   repository the idea names: deploy scripts, infrastructure code, local dev setup, test
   environments. Also list the hole "which other repositories build, deploy, configure or call
   it?" and always ask the user: the code cannot show a repository it does not name. Search
   each one the user names and each one the code names. The lint cannot see a repository you never searched, so list each one you
   searched in the Approach of `design.md`, and say which of them change in which release.
2. **An inventory note per repository**, made by a command, not by reading. A note about a
   file in another repository uses `Quote: none, <reason>`: `--verify-code` reads only the
   repository it runs in. Search every form
   of the name: the module, the class, the task or job name, the route, the config section, the
   environment variables, scripts, tests that patch it, and docs or runbooks. A repository with
   no hits still gets a note with `Count: 0`.
3. **Where each setting comes from.** For every config key the design reads, note where it is
   set today in each environment: production, staging, dev servers, local runs. If the values
   live only in the part being retired, a build order step moves them and names who does it.
4. **The house pattern for moving data.** Find how this codebase already runs a data change: in
   the deploy, as a script, or as a task that can run twice safely. Cite it as the decision's
   `Precedent`. If it is in another repository, write `Precedent quote: none, <reason>`.

## Inventory note

A `code` note with a non-empty `Command:` and `Count:` in digits. Each hit is one bullet that
names the file and line, then ends with `-> step <n>` (a step in Build order) or
`-> keep, <reason>`. The lint checks that every hit names something and is assigned, and that
Count matches the number of hits.

````markdown
### N-007 Every reference to the export service in the app repository
Source: app repository, at the base branch head
Kind: code
Quote: none, the command output is the evidence
Command: grep -rn -e export_service -e ExportClient -e EXPORT_SVC_ .
Count: 5
- app/tasks/export.py:31 queues `run_export` -> step 2
- scripts/backfill_exports.sh:12 calls the service URL -> step 2
- tests/test_export.py:88 patches `ExportClient.send` -> step 3
- docs/runbooks/exports.md:5 says how to restart the service -> step 4
- CHANGELOG.md:210 names the service in old release notes -> keep, history is not rewritten
````

## Design adds

- **Release order.** Each build order step says which release ships it. Say whether code or
  schema goes first, and what runs while old and new code serve traffic together.
- **Stated goals.** If the idea says "no downtime" or "no data loss", that is a goal with a
  requirement. A plan with a gap in it is a contradiction hole for the user, never an
  assumption.
- **At least one `rollout` check.** It runs the release steps in production order on a real
  server, with a probe that would see the downtime or loss the goals rule out. Unit tests do
  not prove the order.

````markdown
### C-009 The two releases run in production order without a failed request
Covers: R-004, R-006
Kind: rollout
Setup: A dev server on the current release with a copy of production-shaped data. A probe sends
  one create and one read request each second and logs each status.
Action: Deploy release 1 with a rolling restart, run the data copy, then deploy release 2 the
  same way.
Expected: The probe logs no status other than 200 and 201. The row count in the new table equals
  the count in the old one.
Fails if: release 2 reads the new table before the copy has run, or old and new code cannot run
  side by side during the restart.
````

## Lint codes

- SL038: `Change` is migration or removal, and no `code` note has a non-empty `Command:`.
- SL039: an inventory hit with no text before `->`, or with no `-> step <n>` or
  `-> keep, <reason>`, a step that is not in Build order, or a Count that is not in digits or
  does not match the hits.
- SL040: `Change` is migration or removal, and no check has `Kind: rollout`.
