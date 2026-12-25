# Review criteria

## Standing and evidence

- Distinguish user choices, review agreements and agent proposals.
  Check the decision's scope and authority independently of its date.
  Look for missing rationale, evidence, status, or a way to verify the
  premise. Distinguish an unverified claim from a disproved one.
- Flag a provisional choice when the task appears complete, abandoned,
  or superseded and the outcome remains unclear. Compare the actual
  committed change with the choice. A commit touching the same file,
  approval of a direction, or a closed thread alone proves no implementation.
  A final agreement to retain behavior needs no code change.
- Recheck assumptions against the applicable revision. Report a newly
  reachable failure, changed requirement or disproved premise with its
  consequences. Age alone never invalidates a decision. A revert may
  leave the rationale valid. Keep uncertainty separate from status.
- For deferred work, identify the return trigger. Distinguish observed,
  pending and unknown conditions. Cite the event that makes work due.
  Reuse existing follow-ups. Do not propose an already rejected change
  when its rationale still holds.

## Dependencies and successors

Follow explicit `DependsOn` and `Supersedes` keys within scope. Search for
a changed key to find possible dependents and verify the exact field in
each full record. A mention in prose is insufficient. Report direct and
transitive effects separately. Distinguish replacement from dependency.

Track the current traversal path and already checked identities. A repeat
on the current path closes a cycle. Show the path and stop that branch.
A shared ancestor on separate paths is not a cycle. Distinguish a missing
target from a target outside the sample or an inaccessible record. Never
infer a successor from recency alone. Check whether a replacement covers
the original scope or leaves branch exceptions intact.

## Duplicates and conflicts

Compare behavior, cause, branch conditions, rationale and adoption.
Equal wording is insufficient. For genuine duplicates propose a canonical
key and identify unique sources, costs, rejected alternatives and incoming
links to preserve. Keep distinct release and beta choices separate when
their contracts differ. A suggested relationship alone is no contradiction.

If two applicable decisions disagree, show both sources, the shared scope
and the smallest question that resolves the conflict. Do the same for an
unresolved disagreement with documentation. Never promote an uncertain
historical lead to break a tie.
