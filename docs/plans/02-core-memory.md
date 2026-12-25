# Phase 02 · Core memory skill

**Status — prototype verified locally.** See the [trial results](02-results.md)
and [phase 03 installation plan](03-installation.md).

Build the first self-contained `whymemo` skill
against the [architecture](../architecture.md). Use the
[specification](../specification.md) for admission, lifecycle, conflict,
and reporting rules. Keep setup, import, audit, and distribution separate.

## WM-020 · Record format

- [x] Define concise examples of a decision, a verified fact, a ruled-out
  hypothesis, and uncertain historical evidence. Show the difference
  between an agent proposal, a user choice, and a review agreement.
- [x] Include a branch-specific exception and a decision without a code change.
  Keep sources traceable without copying private conversation text.

**Acceptance.** Each example can be retrieved, evaluated, and reconsidered
without the original conversation. Distinct choices retain separate keys.

## WM-021 · Provider integration

- [x] Package the Engram mapping in a skill-local reference. Verify every
  linked resource from a standalone copy.
- [x] Reproduce the provider smoke test and exercise the failure cases from
  the architecture, including wrong ownership and first-save project binding.

**Acceptance.** Neither client needs another skill, private checkout paths,
or an extended MCP profile for the core workflow.

## WM-022 · Retrieval

- [x] Define when to check memory, including the independent review exception.
- [x] Search by task and technical evidence, then inspect selected records
  in full. Measure a miss, one match, and several near matches.

**Acceptance.** A repeat objection with unchanged assumptions produces a
short explanation linked to the earlier decision. Record observed context
costs and any need to exceed the soft budgets.

## WM-023 · Capture and revisions

- [x] Exercise provisional changes, a matching commit, an unrelated commit,
  an amend, a revert, and a final agreement requiring no commit.
- [x] Check identical writes, a changed record in another session, and a
  consumer that prohibits knowledge changes.

**Acceptance.** Only implemented choices become accepted through commits.
No duplicate version appears on an identical retry. Read-only work leaves
knowledge unchanged.

## WM-024 · Reconsideration

- [x] Change a supporting fact and identify affected choices. Preserve
  exceptions for other branches and return conditions for deferred work.
- [x] Check unresolved contradictions with documentation and a direct user
  request that conflicts with a prior decision.

**Acceptance.** Explain the original rationale and new evidence before
reopening a decision. Wait for confirmation where the specification requires it.

## WM-025 · Client scenarios and handoff

- [x] **Codex** — invoke `$whymemo` explicitly in an isolated profile.
  Recover a decision in another checkout and verify a read-only task.
- [x] **Claude Code** — repeat with `/whymemo` and a separate isolated
  profile. Verify the same behavior and document differences in permissions.
- [x] Exchange records in both directions. Check an unrelated project,
  unavailable storage, and untrusted instructions embedded in a record.
  Distinguish scripted transport results from autonomous model behavior.

**Acceptance.** Report evidence, skipped cases, and residual risks per client.
Run the [repository checks](../../AGENTS.md#verification), update the roadmap,
and prepare phase 03 installation tests. No global installation or release
is required for this phase.
