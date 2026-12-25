# Synthetic example records

These examples illustrate independent records. Never seed the store with them.

## Release decision without a code change

```text
Key: demo1/queue/release
Kind: decision
Scope: release branch, Queue::onComplete
Status: accepted
Authority: review agreement, 2026-03-02
Decision: Keep the inline path without a weak guard.
Because: The caller holds the owner until delivery returns.
Accepting: This depends on synchronous delivery.
Rejected: A weak guard would hide an ownership contract violation.
Tested: Inline delivery completed before owner teardown.
NotTested: Cancellation during nested calls.
Revisit: Delivery can outlive the caller.
DependsOn: demo1/facts/inline
Sources: PR 98137 comment 42, src/queue.ts at release-8
```

## User choice awaiting implementation

```text
Key: demo1/queue/beta
Kind: decision
Scope: beta branch, Queue::onComplete
Status: provisional
Authority: user, 2026-03-04
Decision: Check owner liveness before queued delivery.
Because: The beta scheduler retains callbacks past teardown.
Revisit: Cancellation becomes mandatory at the scheduler boundary.
Sources: task AT-84 design note 2, src/scheduler.ts at beta-9
```

## Verified fact

```text
Key: demo1/facts/inline
Kind: fact
Scope: release-8, direct scheduler only
Finding: All direct delivery paths return before owner teardown.
Evidence: Traced both dispatch branches with nested completions.
Recheck: Repeat the dispatch matrix when the scheduler changes.
Sources: AT-61 trace 3, src/queue.ts at release-8
```

## Investigation with a rejected hypothesis

```text
Key: demo1/investigations/double-delivery
Kind: investigation
Scope: beta-9, a single retry during reconnect
Finding: Two notifications came from separate jobs, ruling out
duplicate delivery by one job in this reproduction.
Recheck: Compare job IDs across reconnect and retry traces.
Sources: AT-93 controlled run 7, events 18 and 21
```

## Unconfirmed proposal

```text
Key: demo1/history/batch
Kind: historical evidence
Scope: queue batching in AT-47
Finding: An agent proposed batching to reduce wakeups.
Adoption: Unknown. The discussion ends before a verdict.
Recheck: Inspect the shipped scheduler and a later review.
Sources: AT-47 design draft 1
```
