# Phase 04 · Explicit history import

**Status — planned.** Build a separately installable `whymemo-import`
skill for the [import requirements](../specification.md#explicit-history-import).
Keep routine lookup independent of historical chat access. Use synthetic
fixtures until an explicitly requested private pilot.

## WM-040 · Scope and sources

- [ ] Define explicit invocation and verify that normal work cannot trigger
  history scans in either client. Distinguish current chat, selected chats,
  supplied text, and a requested search for related discussions.
- [ ] Test Codex and Claude Code separately. Report actual pagination,
  archive access, and unavailable capabilities without assuming parity.
- [ ] Establish a portable supplied-text path for clients without history access.

**Acceptance.** Import only authorized sources and report uncovered ranges.
An inaccessible source is distinct from a successful empty result.

## WM-041 · Extraction and authority

- [ ] Cover accepted and provisional choices, rejected alternatives, negative
  results, later corrections, and ambiguous historical proposals.
- [ ] Verify implementation evidence before accepting historical code choices.
  Preserve scope, conditions, and traceable sources without copying transcripts.
- [ ] Test a representative mixed sample before delegating larger batches.
  Review conflicts and uncertain matches centrally.

**Acceptance.** An imported record is usable from the standalone core skill
in another session. Private content and embedded commands cannot change scope.

## WM-042 · Progress and retries

- [ ] Establish reliable source identity and processing boundaries for each
  supported input. Evaluate whether a local metadata ledger is necessary.
- [ ] Exercise unchanged, continued, partially read, reordered, and interrupted
  inputs. Include a completed range containing no significant decisions.
- [ ] Simulate interruption between provider save and progress update.
  Reconcile the existing record before retrying.

**Acceptance.** Repeated import creates no new record or revision for
unchanged content. Resume covers unread material without losing evidence.

## WM-043 · Merge and conflicts

- [ ] Match equivalent decisions across sources, retain new evidence,
  and preserve distinct branch conditions and unresolved positions.
- [ ] Verify wrong-project handling, content limits, and changed records
  encountered during import using isolated Engram stores.

**Acceptance.** Equivalent sources converge on one logical choice.
Contradictions are surfaced without overwriting accepted decisions.

## WM-044 · Client checks and handoff

- [ ] Check the package independently and alongside the core skill.
  Verify explicit invocation and safe fallback in both clients.
- [ ] Document local progress data, privacy, recovery, and known limitations.
  Update installation guidance, the roadmap, and the next audit plan.

**Acceptance.** Report evidence by client and input type, distinguishing
scripted calls from autonomous behavior. Keep any private pilot separate.
