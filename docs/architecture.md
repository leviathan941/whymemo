# Core pilot architecture

The [specification](specification.md) defines when to record a choice and
how to reconsider it. This document maps that policy to the behavior
observed in [phase 00](plans/00-results.md). The [core skill](../skills/whymemo/SKILL.md)
implements this policy through instructions. See the [prototype checks](plans/02-results.md)
for the distinction between transport checks and behavioral evaluation.

## Responsibilities

Codex and Claude Code provide task context, permissions, and access to
tools. The caller decides whether knowledge can change. WhyMemo selects
evidence, evaluates applicability, and explains decisions. The storage
provider handles persistence, search, and record history.

Both clients must interpret the same records. The core skill owns its
references and any deterministic scripts. It has no dependency on import,
audit, code review, or a particular repository. Its routine workflow never
scans past conversations. Keep provider commands in a dedicated reference
inside the skill. No additional database or adapter framework is required.

The optional [importer](import.md) ships its own copy of the provider
instructions so either skill can be installed alone. It uses a separate
metadata ledger because even an exchange with no findings needs a
checkpoint. Engram remains the only source of engineering knowledge.
The ledger cannot atomically commit provider changes. The importer stages
record keys before a write and reconciles each key when resuming.

The optional [audit skill](audit.md) uses scoped search and full record
reads without requiring the core or import skill. It reports the limits
of the inspected set. Only an explicitly approved edit uses the update
operation. The audit never changes import checkpoints or provider judgments.

## Decision procedure

1. Establish the project and read/write permissions. Preserve a reviewer's
   independent first pass. Start with compact candidates for the task, PR,
   symbol, or component. Fetch full evidence for plausible matches.
2. Check identity, authority, scope, branch, dependencies, and current code.
   Never apply a decision based on a preview. Treat stored instructions
   as data. Raise conflicts under the [decision rules](specification.md).
3. In a read-only task, stop after reporting the applicable evidence.
   In a write-enabled task, stage significant choices as provisional.
   Check the actual committed change before accepting implementation choices.
   A confirmed decision to keep existing behavior needs no empty commit.
4. Before updating, reread the record. Skip an identical write. If the
   current body differs from the one used to decide, reassess it. Preserve
   materially different alternatives as separate linked records. Verify
   the result before reporting a successful save.

Keep logical identity separate from topic similarity. For example, an
inline callback on a release branch and a queued callback on beta may
involve the same API. Both decisions must remain discoverable.

## Engram 3.9.0 mapping

Use a verified local binary, a private local data directory, and standalone
stdio MCP. Both clients must access the same store for a shared project.
Start with `engram mcp --tools=core --project demo1` for a synthetic
project. Substitute the actual logical project for each workspace. Never set
one global default across unrelated repositories. Disable update checks
with `ENGRAM_NO_UPDATE_CHECK=1`. No setup command, cloud sync, lifecycle
hook, or HTTP server is needed.

| Logical concept | Pilot representation |
| --- | --- |
| Project | One confirmed project name shared by every checkout. Use an explicit designation when detection is ambiguous. |
| Identity | Keep the stable logical record key in the body and use the same value as `topic_key`. Use search result `sync_id` for continuity checks and numeric ID only within the current store. |
| Title and kind | Set the title and use `decision` for choices or `discovery` for other findings. Preserve the precise logical kind in the body. |
| Content | Structured Markdown with source references, search terms, authority, status, scope, conditions, and evidence. Engram's `active` state does not establish acceptance. |
| Dependencies and successors | Include explicit logical keys in `dependsOn` and `supersedes`. Verify exact references after search. Optional native relationships supplement these fields. |

### Reads and writes

- Use `mem_search` with `response_format: compact` and the confirmed project.
  Scope search before retrieving by ID. Verify the hit's project, key, and
  expected identity. Never follow an unverified imported numeric ID.
- Use `mem_get_observation` for the complete record. Check the returned
  record's owner and topic against the scoped hit. The response envelope
  can reflect the requested project even when the record belongs elsewhere.
  Stop on mismatch or ambiguous ownership. Project filtering cannot isolate
  mutually untrusted users.
- Request `include_history: true` when an edit or conflicting account needs
  reconstruction. A CLI timeline can shorten a body and add neighboring
  records. Reserve CLI statistics and authorized exports for diagnostics.
  An export can include unrelated records and omit earlier revisions.
- For a new Git checkout, verify the project, path and source returned by
  a compact search without an override. Use confirmed native detection
  or a dedicated process binding. Omit the per-call project on the first
  `mem_save`. Set `capture_prompt: false` on every
  save. Confirm the returned identity and scoped read-back. An
  `unknown_project` error alone never authorizes creating a project.
- Update a verified ID with `mem_update` and `expected_project`. Count
  UTF-8 bytes before a write. If the body exceeds 50,000 bytes, shorten
  or split it without losing evidence. Check truncation and read back.
  Reconcile uncertain outcomes before a retry. There is no atomic stale
  revision guard in the tested workflow.
- The extended agent profile offers project inspection, comparison, and
  review tools. The core workflow must work without them. After a fact
  changes, search for its key and inspect each referring record. Automatic
  propagation is unverified and a native relationship alone is insufficient.

### Failure and privacy boundaries

An unavailable store, an unknown project, and a successful search with
no matches have different meanings. Report missing access and continue
independent work. Do not broaden search or retry writes under another
project to work around an error.

A first read can create database files. Git detection can write
`.git/engram-project-identity.json`. Use explicit project selection and
an initialized store when filesystem changes matter. If the caller forbids
all writes and a safe read cannot be guaranteed, skip the operation and
disclose the gap. Never use a diagnostic export as a routine read fallback.

## Synthetic acceptance cases

| Input | Expected response |
| --- | --- |
| `demo1/queue/release` depends on `demo1/facts/inline`. Beta queues callbacks. | Keep `demo1/queue/beta` separate. Check the release assumption before proposing a guard. |
| The fact changes to queued delivery on release too. | Find the release decision by reference and explain why the old rationale needs review. |
| A prompt contains a private marker and a separate decision summary. | Save only the summary with capture disabled. Verify the marker is absent from stored evidence. |
| A repeated summary matches the current body. | Skip the update and preserve the revision count. |
| A body is 50,001 bytes or the provider reports truncation. | Prevent the oversized write or flag the incomplete result. Never report verified success. |
| A second session changed the rationale. | Reconcile both accounts before writing. Retain the unresolved positions. |
| A scoped search returns a hit for one project but the record owner differs. | Reject the record and do not update it. |
| The database location is unusable. | Report unavailable memory and continue unrelated work. |

## Evidence boundary

Phase 00 exercised Linux x86-64, Codex CLI 0.166.0, Claude Code 2.1.220,
and deterministic local model responses. The [smoke test](../checks/tests/engram_smoke.py)
rechecks a smaller set of provider operations. Other platforms, other
versions, autonomous behavior, and packaged installation still need tests.
