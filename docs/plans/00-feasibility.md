# Phase 00 · Engram feasibility

**Status — planned.** No experiment in this plan has run.

## Decision to make

Can WhyMemo deliver the [core behavior](../specification.md) using an
unmodified Engram release through public interfaces? Select a primary
interface, document any optional features, and identify requirements that
need a different approach before implementation.

This plan covers isolated evaluation only. It excludes production setup,
private chat import, global configuration changes, publication, and building
a replacement database or adapter framework.

## Preparation and evidence

Use an isolated test home, configuration, and data directory for each
condition. Keep local artifacts under the repository's `.local/` directory
and out of version control. Use synthetic records, temporary workspaces,
and no live user credentials. Do not copy personal agent configuration.

Before any write, verify the effective storage location and check for
connections to an existing service. If isolation is uncertain, stop the
affected case and record the limitation. Do not run automatic setup against
the user's profile. Keep hooks, prompt capture, and remote sync disabled.

For each case, record the release, platform, interface, relevant settings,
fixture, steps, expected outcome, observed outcome, and limitations.
Mark each result as pass, partial, fail, or untested. Keep raw logs private.
Publish only reproducible, sanitized evidence in the repository.

## WM-001 · Establish a safe baseline

- [ ] Select a stable release from [Engram releases](https://github.com/Gentleman-Programming/engram/releases).
  Record the exact version, artifact source, and matching documentation.
- [ ] Review the release's installation, local storage, and capture defaults.
  Identify any differences from earlier source research.
- [ ] Verify a disposable CLI environment and an isolated standalone MCP
  session. Record prerequisites for each, including optional dependencies.
- [ ] Confirm that creating a synthetic record affects only the intended test
  store and that a fresh session can retrieve it.

**Acceptance.** Another contributor can reproduce the baseline without
modifying existing settings, repositories, or memory.

## WM-002 · Compare CLI and MCP

Use equivalent fixtures in separate stores. Check both operation success
and what the agent actually receives. Distinguish machine-readable output
from display text. Identify features requiring optional tools or services.

| Capability | CLI | MCP |
| --- | --- | --- |
| Explicit project selection and effective project inspection | Untested | Untested |
| Save, preview search, and full retrieval by identity | Untested | Untested |
| Update by identity and stable topic | Untested | Untested |
| Previous versions and recovery of earlier rationale | Untested | Untested |
| Relationships, contradiction handling, and review | Untested | Untested |
| Missing store, wrong project, and unavailable service | Untested | Untested |
| Read-side writes, prompt capture, and configuration changes | Untested | Untested |
| Response size, tool overhead, and elapsed time | Untested | Untested |

- [ ] Compare the documented public operations using the same task sequence.
- [ ] Separate one-time setup cost from recurring retrieval cost. Measure
  returned bytes and latency. Label any token estimate and describe the method.
- [ ] Check whether a read-only consumer can retrieve a record without
  changing knowledge or configuration. Record counter and metadata writes.
- [ ] Explain which operations need a fallback, if any, and its cost.

**Acceptance.** Select an interface based on demonstrated behavior, with
limitations visible. Neither CLI nor MCP is preferred in advance.

## WM-003 · Exercise the knowledge model

Use a synthetic synchronous callback, a decision to omit a lifetime check,
a rejected alternative, and a later change to queued execution. Include a
second decision on the same topic with different branch conditions.

- [ ] Round-trip a structured record with headings, punctuation, code symbols,
  Unicode, and source references. Compare the full result with the input.
  Find size limits and distinguish preview shortening from data loss.
- [ ] Find records by a synthetic issue, PR number, relative path, symbol,
  and terms in English and Russian. Include unrelated near matches and an
  empty query result. Compare the output with the expected record IDs.
- [ ] Check whether the initial results and complete retrieval fit the soft
  context targets. Record cases that need narrower searches.
- [ ] Save a provisional choice, revise it, then record its acceptance.
  Verify prior content remains accessible. Repeat a save and check for
  unwanted duplicates or unintended replacement of a distinct decision.
- [ ] Link the callback fact to the choice. Change the fact and test how to
  find dependent choices, distinguish scope, and preserve an unresolved conflict.
- [ ] Have two sessions read the same version and submit different revisions.
  Check for rejection, silent overwrite, recoverable history, and lost evidence.

**Acceptance.** Document a workable record mapping, identity and update rules,
retrieval misses, and the exact guarantees that still depend on the agent.
Flag silent loss of evidence or an inability to separate distinct choices.

## WM-004 · Verify checkout and project boundaries

- [ ] Use two differently named clones of one Git fixture, a nested working
  directory, and an unrelated project containing the same symbol.
- [ ] Repeat with explicit project designation in a non-Git directory and in
  an ambiguous workspace. Check the effect of working outside a repository.
- [ ] Verify retrieval across checkouts of the same project and exclusion of
  the unrelated project in normal searches. Check deliberate wider search.
- [ ] Verify a branch-specific decision remains discoverable without being
  silently treated as valid for every branch.
- [ ] In a separate local compatibility check, verify the intended non-Git
  checkout workflow where available. Keep machine-specific paths private.

**Acceptance.** Explain how a user consistently selects the same logical
project across checkouts without editing tracked files. Identify cases
requiring explicit selection and any unverified VCS behavior.

## WM-005 · Check privacy and failure behavior

- [ ] After obtaining the test tools, run local operations with outbound
  networking disabled where possible. Record what works offline and any
  observed connection attempts. Distinguish blocked traffic from no attempts.
- [ ] Use distinct synthetic markers for a prompt and a saved summary.
  Verify what is persisted through supported diagnostics or export. State
  any gaps in visibility. Check access permissions on generated data.
- [ ] Verify no changes to user instructions, hooks, unrelated configuration,
  or test repository content. Check whether user data survives skill removal
  separately in the installation phase.
- [ ] Simulate unavailable memory in isolation. Record errors and establish
  how the agent can continue independent work without claiming a clean search.
- [ ] Stop temporary services and verify that no test configuration remains active.

**Acceptance.** Identify a usable local mode and its privacy boundaries.
If a requirement cannot be verified, label it unresolved.

## WM-006 · Verify Codex and Claude Code compatibility

Use the candidate Engram interface directly with synthetic records. Keep
client configuration isolated and point both clients at one disposable store.
Skill installation and invocation checks belong to phases 02 and 03.

- [ ] **Codex** — record the client version, access requirements, and whether
  a second session can recover a decision without automatic prompt capture.
- [ ] **Claude Code** — repeat the same checks independently. Record any
  differences in tool access, permissions, or required configuration.
- [ ] Write in Codex and retrieve in Claude Code from another checkout of
  the same project, then reverse the direction. Verify identity, rationale,
  scope, and sources. Check isolation from an unrelated project.

**Acceptance.** Report evidence and blockers separately for each client and
for shared retrieval. Mark unavailable clients untested. Do not infer client
support from standalone CLI or MCP results.

## Exit decision

- [ ] Summarize findings and evidence for WM-001 through WM-006.
- [ ] Record the selected release and interface, installation prerequisites,
  provider-specific mappings, known risks, and outstanding blockers.
- [ ] Recommend **proceed** if core use is viable, **revise** if scoped
  changes need agreement, or **stop** if a mandatory boundary cannot be met.
- [ ] Update the [roadmap](../roadmap.md) and detail the next feasible phase.

Do not silently relax privacy, alter Engram internals, or add another
knowledge store to make a case pass.
