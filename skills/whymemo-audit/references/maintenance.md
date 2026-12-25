# Approved maintenance only

1. Establish the exact keys, edits and authorization. A general cleanup
   request permits proposals only. If the caller is read-only, stop.
   If a requested action conflicts with a standing choice, show its date,
   rationale and new evidence and wait for confirmation before acting.
   Respect a refusal. Do not silently override an agreement.
2. Repeat the [scoped search and full read](engram.md) immediately before
   each edit. Compare owner, topic, sync ID, revision and body against
   the reviewed version. Recheck source evidence and the approved scope.
   On drift, ambiguity or missing permission, stop that edit and report
   what changed. A previous approval does not cover new content.
3. Preserve sources, unique evidence, rationale, dependencies, and valid
   exceptions. For an approved duplicate consolidation, first verify
   the canonical record contains all distinct evidence. Only then link
   an approved predecessor to that key. Do not erase the old record.
   Do not treat unresolved doubt as a new status. Skip identical edits.
4. For this pilot edit existing records only. Use `mem_update` with the
   verified numeric `id`, `expected_project` and complete revised `content`.
   Keep the logical key. Reject bodies exceeding 50,000 UTF-8 bytes.
   There is no atomic stale-write guard. Avoid parallel writers.
5. Check errors and truncation. Repeat the scoped search and full read,
   verifying identity, unchanged evidence, and intended changes. Confirm
   previous content through history where needed. On uncertain outcome,
   reconcile before any retry. Report partial completion and remaining
   links separately. Do not attempt dependent edits after a failed write.

Only propose permanent deletion for a separate user decision. Explain
retained history and possible backup copies. Never perform a purge or
change import progress during an audit.
