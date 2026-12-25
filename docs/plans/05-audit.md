# Phase 05 · Explicit memory audit

**Status — verified locally on synthetic records.** See the [trial results](05-results.md),
[audit guide](../audit.md), and [evaluation plan](06-evaluation.md).

Build a separately installable `whymemo-audit` for the
[review and privacy requirements](../specification.md#explicit-audit-and-privacy).
Use synthetic stores and include records created by explicit import.

## WM-050 · Scope and evidence

- [x] Verify explicit-only invocation in Codex and Claude Code, independently
  and alongside other skills. Default to reporting findings without writes.
- [x] Scope the audit to a confirmed project or requested subset. Check
  coverage of available provider operations, limits, and incomplete results.
- [x] Find unfinished choices, missing rationale, contradicted facts, likely
  duplicates, and deferrals whose triggers are now observable.

**Acceptance.** Distinguish an empty result from unavailable evidence and
a bounded sample from a complete inventory. Do not scan old chats.

## WM-051 · Reconsideration

- [x] Trace dependencies and successors. Check changes in branch conditions,
  contracts, code and documentation before challenging a prior choice.
- [x] Preserve valid exceptions. Separate newer evidence from authority to
  replace a decision. Test conflicting sources, broken links and cycles.
- [x] Include a suspected relationship raised by the provider for distinct
  branch-specific choices. Test core-only behavior.

**Acceptance.** Explain why each material finding warrants attention,
with references and uncertainty. Avoid recommending a repeated fix.

## WM-052 · Maintenance and evaluation handoff

- [x] Keep review findings separate from approved edits. Recheck ownership,
  current contents, and write permissions before changes. Verify read-back.
- [x] Test stale writes, withheld confirmation and read-only callers.
  Never automatically purge records or progress.
- [x] Document standalone installation, audit examples, and limitations.
  Run contributor checks and plan the comparison against both baselines.

**Acceptance.** A report-only audit leaves knowledge unchanged. Any
authorized maintenance preserves history and distinct evidence. Report
outstanding client and provider limitations before phase 06.
