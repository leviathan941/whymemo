# Record rules

Save only knowledge that prevents likely rework, a repeated rejected fix,
or a broken agreement. Skip routine details and easily rediscovered facts.
Use the user's or project's language. Exclude credentials, personal data,
raw prompts, private transcripts, and command logs.

## Write a concise Markdown body

- Give each choice a stable key such as `demo1/queue/release`. Keep one
  key through refinements. Use separate keys for branch exceptions and
  replacement decisions. Merge only proven duplicates, retaining sources.
- Lead with key, kind, scope, and for decisions, status, date and authority
  (user, review agreement, or agent). Mark unknown provenance explicitly.
  Keep scope as narrow as justified. Only the user sets global preferences.
- State the choice or finding, why it holds, and traceable evidence.
  Include accepted costs, rejected alternatives and reasons, actual checks,
  important untested assumptions, return triggers, `dependsOn`, or
  `supersedes` where relevant. Include task, PR, revision, relative path
  and symbols when known. Distinguish private choices from public agreement.
- Record a fact only if verified, costly to recover and likely useful again.
  For facts and investigations include conditions, evidence and a way to
  recheck. Keep valuable but unconfirmed adoption as historical evidence.
  A suggestion, silence, or closed thread alone never proves agreement.

## Update decisions

- Use exactly one status value from `provisional`, `accepted`, `deferred`,
  `rejected`, `superseded`, or `obsolete`. Keep uncertainty in a separate
  `Review note`. For an unexplained revert, preserve the previous status
  and note that implementation is absent and needs review.
- Keep implementation choices `provisional` through discussion, including
  user approval. Freely revise tentative work. On resumption verify it
  against current evidence. Unfinished work has no automatic expiry.
- After a successful commit, link its revision and mark only choices
  implemented by that diff `accepted`. An unrelated commit changes nothing.
  For a deliberate no-change decision, final user confirmation or review
  agreement suffices. Record a postponement as `deferred` with its trigger.
- Inspect the actual change after amend, squash, rebase or revert.
  A hash change alone leaves the rationale intact. A reverted implementation
  calls for review. Mark `rejected` only for confirmed abandonment.
- Preserve incompatible positions until resolved. Link the confirmed
  successor before marking its predecessor `superseded`. Mark `obsolete`
  only on definite loss of applicability across its stated scope. Track
  doubts separately as review notes. Preserve history. Permanent deletion
  requires explicit user authorization and disclosure of residual copies.

See [synthetic examples](examples.md) when choosing a kind or scope.
