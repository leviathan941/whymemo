# Historical evidence and merge rules

Write a short Markdown body in the user's or project's language. Include
a stable `Key`, `Kind`, narrow `Scope`, and `Sources` with safe references
to the source and unit, plus revision or review evidence when available.
Never copy raw conversations, prompts, tool logs, credentials, personal
data, or private paths. Distinguish commitments by users, reviewers and
agents. Keep a private user choice separate from public review agreement.

- **Decision.** State the choice, rationale, authority, date, and status.
  Write exactly one lifecycle value on the status line, for example
  `Status: accepted`. Use `provisional`, `accepted`, `deferred`, `rejected`,
  `superseded`, or `obsolete`. Put caveats on a separate `Review note` line.
  Include accepted costs, rejected options and reasons, checks performed,
  untested assumptions, return triggers, and dependency keys when material.
  A final agreement requiring no implementation can be `accepted`.
  Verify the relevant committed diff or an agreed choice reflected in
  a known committed revision before accepting implementation. If the
  original commit is unknown, say so. Pending implementation stays
  `provisional`. A deferral needs a return condition.
- **Fact or investigation.** Keep costly, reusable findings, including
  ruled-out hypotheses, with conditions, evidence and a recheck method.
  Distinguish observed results from inference.
- **Historical evidence.** A proposal, silence, closed thread or assistant
  claim alone does not establish adoption. Keep a valuable uncertain lead
  explicitly nonbinding or omit it.

Search by stable keys, task, symbols and behavior. Compare full records.
When the scope, choice and rationale match, retain the canonical key and
append only genuinely new evidence. Preserve useful earlier sources.
An already represented source and conclusion need no rewrite, even if a
new summary would phrase them differently. Keep distinct branch conditions
under separate keys. A later correction can change which conclusion stands.
Never infer replacement from recency alone.

For a confirmed replacement, link the successor with `Supersedes` before
marking the old decision `superseded`. Use `rejected` only for confirmed
abandonment and `obsolete` only for definite loss of scope. Never silently
overturn accepted decisions. If sources conflict or a match is uncertain,
retain both positions in the report, leave that unit pending and ask for
the smallest clarification. Continue independent units.
