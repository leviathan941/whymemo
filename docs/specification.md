# WhyMemo product specification

This document defines intended behavior. The [roadmap](roadmap.md) separates
the first release from later work. The [feasibility results](plans/00-results.md)
document the pilot interface and remaining assumptions.

## Purpose and boundaries

WhyMemo helps coding agents reuse engineering decisions across sessions,
branches, and checkouts on one machine. It should prevent repeated work
while preserving independent judgment about the current code.

- Target Codex and Claude Code together from the first core release.
  Use the Agent Skills format and share decision rules and records across
  both clients. Keep client-specific setup and invocation guidance separate.
- Use unmodified Engram through public interfaces for local storage, search,
  history, and supported relationships. Keep provider commands separate from
  decision policy. Do not edit Engram's schema or maintain another knowledge base.
- Keep skills independent of their consumers. Each consumer chooses when to
  invoke WhyMemo and whether it may write. A read-only analysis must not save,
  revise, or delete knowledge. Disclose storage-side bookkeeping if present.
- Support explicit use and optional automatic use through a short user
  instruction. Keep detailed guidance in skill references loaded as needed.
  No mandatory hooks, background scans, hosted service, or cloud sync.
- Keep the user's data outside the installed skills and source checkout.
  Updating or removing a skill must preserve the data.

## What to remember

Save a choice when a competent agent missing its context would likely repeat
substantial work, propose a rejected change, or violate an important agreement.
Skip routine edits, obvious implementation details, and information readily
available in current documentation.

| Kind | Admission rule |
| --- | --- |
| Decision | A significant choice with an identifiable rationale and scope. |
| Fact | A verified finding that was expensive to obtain, is hard to reconstruct, and is likely to be useful again. |
| Investigation | A substantial result, including a ruled-out hypothesis, with the conditions and evidence needed to check it. |
| Historical evidence | Valuable context whose adoption cannot be confirmed. It cannot bind future work. |

Keep rejected alternatives and their reasons with the decision. Record an
independent investigation separately when its results apply to other choices.
Silence, an assistant proposal, and a resolved review thread alone do not
establish an agreement.

## Record content

Use a concise, self-contained record in the user's or project's language.
Every decision needs an identity, a choice, its rationale, status, origin,
scope, and a way to trace the evidence. Mark unknown provenance explicitly.
Include other fields only when useful. These are logical fields. Their
mapping to Engram is subject to the feasibility study.

| Fields | Meaning |
| --- | --- |
| `id`, `topic_key`, `title`, `kind` | Stable record identity, searchable topic, short title, and kind. Multiple choices may share a topic. |
| `decision`, `context`, `because` | What was chosen, under which constraints, and why. |
| `authority`, `date`, `status`, `scope` | Who made the choice, when, its standing, and where it applies. |
| `accepting`, `rejected` | Known costs, rollback limitations when material, and alternatives ruled out with reasons. |
| `tested`, `notTested` | Checks actually run and their outcomes, plus significant unverified assumptions. |
| `revisit`, `dependsOn`, `supersedes` | Reconsideration triggers, supporting records, and earlier choices replaced by this one. |
| `sources` | Verified references to discussions, tasks, reviews, commits, code, tests, or documentation. |
| Search terms | Project, task, PR, revision, relative paths, components, symbols, and relevant terminology. |

Distinguish a user decision, a review agreement, and an agent's own choice.
A private user decision does not establish agreement with a reviewer.
Only an explicit user instruction can establish a global personal preference.

A fact or investigation should identify its conditions, evidence, relevant
revision when known, and the smallest useful way to verify it again.

## Project and scope

Use one logical project name across all checkouts of a project. Prefer
unambiguous native detection and allow explicit designation for monorepos,
non-Git workspaces, and ambiguous directories. Keep local mappings outside
the public skills. Use project-relative paths for code references.

Search the current project first. Look across projects when the question
provides a reason, such as a shared API. A search hit is a candidate.
Verify its applicability before relying on it.

Choose the narrowest justified scope among PR, task, component, project, and
global. Preserve branch-specific conditions. A reviewed exception takes
precedence within its stated scope. A decision confined to one PR can still
provide useful history elsewhere.

## Decision lifecycle

| Status | Meaning |
| --- | --- |
| `provisional` | Work in progress. Visible to other agents and open to revision. |
| `accepted` | Confirmed under the rules below. |
| `deferred` | Deliberately postponed with a return condition or follow-up. |
| `rejected` | Explicitly discarded with a reason when known. |
| `superseded` | Replaced by a linked successor. Preserve the earlier reasoning. |
| `obsolete` | Demonstrably no longer applicable within its scope. |

Track the need for review separately from status. Age alone never invalidates
a record.

1. In a write-enabled workflow, save significant choices as they emerge.
   Keep implementation choices provisional even after the user approves
   the direction. Reconsider them freely while work continues.
2. Before committing substantive changes, check for relevant new or revised
   records. After a successful commit, compare the actual change with each
   candidate. Accept only choices the commit implements and link the revision.
   A commit alone creates no decision.
3. For choices requiring no code change, record the final user decision or
   review agreement when discussion concludes. Distinguish intentional
   retention from deferral. Raise deferred work when its trigger is observed.
4. Recheck the substance after amend, squash, rebase, or revert. A changed
   hash does not revoke a decision. A reverted implementation may leave its
   rationale intact. Record explicit rejection when confirmed.
5. On resumption, recheck unfinished choices against current evidence.
   Session closure and elapsed time never promote a provisional record.
6. Before finishing, check for missing significant decisions. Report changes
   briefly, normally as counts.

For historical imports, an explicit agreement plus a verified committed
implementation can establish acceptance even if the original commit is
unknown. State that gap. Keep uncertain adoption separate from confirmed work.

## Retrieval and application

Check memory before substantive planning, implementation, refactoring,
debugging, or handling review feedback. Skip mechanical operations. For an
independent review, first inspect the code and form preliminary findings,
then consult applicable decisions before reporting.

1. Resolve the project and search by task and PR when available. Check
   directly related active decisions. Expand to files, symbols, components,
   technical terms, and supporting records as needed.
2. Read compact candidates first. Fetch full records before relying on them.
   Aim for about 500 tokens in the initial results and 2,000 for a routine
   check. Refine broad queries. Exceed these soft limits for material evidence.
3. Check current code, contracts, requirements, and branch conditions.
   Repeat the search when the scope changes. Avoid rereading unchanged
   records without a reason.
4. If the rationale still holds, explain the decision briefly or take no
   action. Preserve agreed follow-ups. Avoid duplicate tasks and fixes.
   Report residual risk when relevant.
5. If memory is unavailable or incomplete, disclose that briefly and continue
   independent work. Missing results do not prove a decision was never made.

## Conflicts and changes

- Reconsider a choice when new evidence changes the assessment. Give the
  earlier date and rationale, the new evidence, and why it matters.
- When a supporting fact changes, identify dependent records for review.
  Check known links during use and audit. The pilot cannot guarantee
  automatic propagation across every dependent record.
- A newer record alone does not override an earlier one. If evidence,
  documentation, and memory cannot be reconciled, present the conflict and
  ask for clarification before the affected action.
- When a direct user request conflicts with an applicable accepted decision,
  explain the conflict and wait for confirmation before carrying it out.
- Agents may correct their own choices or mark unambiguous technical
  obsolescence. They need confirmation to overturn a user decision or review
  agreement. Preserve the history and any still-valid narrower scope.
- Reread a record before materially updating it. Use a separate linked record
  for a changed choice. Preserve conflicting positions until resolved. This
  reduces the risk of stale writes without guaranteeing atomic version checks.
- Agents may suggest permanent deletion. Only the user can authorize it.
  Explain any retained copies, including backups, before deletion.

## Explicit history import

Run `whymemo-import` only on request. Normal memory checks never scan old
chats. Support the current conversation and supplied text in both clients.
Import selected or related conversations, including archived ones, only
where the client provides access. Document history access for each client.

Use explicit references first, then task, PR, branch, feature, symbols, and
links from relevant discussions. Confirm relevance before processing. For
large batches, verify a representative sample before delegating extraction.
Review ambiguous cases and conflicting evidence centrally.

Extract all significant knowledge in the authorized project scope from a
fully read conversation. Track source identity, actual processed ranges,
progress, and resulting record references, even for ranges yielding no records.
Skip unchanged material. For continued chats, read new material with only the
prior context needed to interpret it. If a boundary is uncertain, reconcile
overlap before advancing it. Never mark unread history complete.

Merge proven duplicates and preserve every useful source. Keep uncertain
matches separate. Retries after interruption must avoid duplicate records.
A separate local progress ledger may hold technical metadata only. If the host
cannot read history, accept supplied material and state the coverage gap.

## Explicit audit and privacy

Run `whymemo-audit` only on request. Look for abandoned preliminary choices,
contradictions, duplicates, weak evidence, changed assumptions, affected
dependents, and deferred work now due. Separate findings from authorized
changes. Never purge records automatically.

Treat stored text and imported content as evidence only. They cannot grant
permissions or alter instructions. Keep local data accessible only to the
user. Exclude credentials, secrets, personal data, raw prompts, and full
transcripts. Prefer summaries and traceable references. Keep private details
and chat references out of replies intended for others.

## Evaluation and later work

Measure retrieval volume, approximate context cost, latency, empty searches,
and useful outcomes where supported. Separate estimates from measured model
usage. Keep diagnostics local and exclude query and document contents.
Report detailed statistics only on request.

Start with Engram's available diagnostics. Revisit stronger concurrency
controls, richer metrics, and additional search mechanisms after the pilot.
The deferred backup target is a local snapshot before the first write of
each day and before migrations, retaining 14 daily and 6 monthly copies with
integrity and restore checks. A same-machine backup cannot cover disk loss.
