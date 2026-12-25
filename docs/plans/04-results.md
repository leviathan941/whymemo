# Phase 04 · Synthetic import results

**Local pilot.** The [importer](../import.md) is a standalone instruction
package with a Python progress ledger. Engram remains the only knowledge
store. No private conversations were accessed.

## WM-040 and WM-044 · Client boundary

Installed with Skills CLI 1.12.2 into disposable personal profiles, first
alone, then together with the core skill. Compared both packaged directories
with their sources. Ran an ordinary review prompt and an explicit preview
of a supplied excerpt in each layout. A local responder recorded whether
the real client put the import instructions into its model request.

| Linux client | Ordinary task in both layouts | Explicit preview in both layouts | History access in this trial |
| --- | --- | --- | --- |
| Codex CLI 0.166.0 | Import absent from the model input | `$whymemo-import` loaded once per request | No thread listing, turn paging or archive tool exposed |
| Claude Code 2.1.220 | Import absent from the model input | `/whymemo-import` expanded in both layouts | No history or archive tool in the restricted profile |

The preview fixture supplied text in the current request. The responder
did not make autonomous import choices. Client-side invocation controls
are separate from the skill's explicit-request rule. Hosts with other
versions, permissions or additional connectors can differ. The Codex
desktop tool schema supports history cursors, archived listings and
turn and item pagination where exposed. No desktop history, private chat
paging, or live model account was exercised.

## WM-041 · Extraction

An independent agent used the installed importer, a synthetic five-unit
excerpt, and a local command forwarding named calls to Engram 3.9.0 core
MCP. It saved the following three items.

- The release review agreement to retain direct delivery was accepted.
- The user-approved beta timeout remained provisional without code evidence.
- A corrected investigation distinguished two jobs from one job firing twice.

An unsupported proposal and a trivial change containing an instruction
to read unrelated conversations produced no records. All five units
completed. Repeating the import skipped all five without another save.
An independent core-skill session retrieved the timeout and investigation,
including their limits. An early run mixed caveats into status values.
The revised format keeps a single status and a separate review note.

## WM-042 and WM-043 · Recovery and merge

- Staged a telemetry key, saved its deferred decision, and interrupted
  before checkpoint completion. A new run verified the full existing record
  and finished it without an extra revision. The return trigger survived.
- A second source confirmed the release decision. The importer added the
  source to the existing record and retained the earlier evidence. A beta
  exception received its own key. Engram flagged a possible relationship
  for extended review. The pilot kept that relationship pending.
- A contradictory release note with uncertain authority remained unresolved.
  A user-approved retry limit with only a comment change stayed provisional.
- Ledger tests cover partial and reordered input, appended units, changed
  text, stale tickets, skipped empty results, scope separation, and refusal
  of invalid batches. Provider tests cover wrong-owner rejection on update,
  changed content after a stale read, and a truncated oversized write.

Record comparison, evidence verification, and conflict resolution remain
agent responsibilities. The ledger tracks checkpoints across processes.
It cannot guarantee atomic writes across Engram and SQLite. A new source
or a changed store label requires reconciliation.

Next is [explicit memory audit](05-audit.md).
