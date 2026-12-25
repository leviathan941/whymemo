# Audit engineering memory

Use the optional audit skill to check which stored decisions still apply.
The default output is a report. An audit never starts a chat import or
a background job. You can install it without the other WhyMemo skills.

## Install

[Connect local Engram](installation.md#connect-engram), then run the
command for your client from the WhyMemo checkout.

```sh
# Codex
DISABLE_TELEMETRY=1 npx skills@latest add "$PWD" --skill whymemo-audit -a codex -g --copy

# Claude Code
DISABLE_TELEMETRY=1 npx skills@latest add "$PWD" --skill whymemo-audit -a claude-code -g --copy
```

For the complete set, use `--skill whymemo whymemo-import whymemo-audit`.
For a [manual installation](installation.md#manual-copy), preserve the
manifest, client policy and references. Audit needs only the Engram core
profile. The import progress script is unrelated to auditing.

## Choose a question

Start with a narrow scope, especially on a large project. In Codex, try
a report about an event that might have invalidated a decision.

> $whymemo-audit Check the release decisions about cache refresh.
> Delivery now runs on a queue. Which assumptions need another look?

In Claude Code, try a bounded comparison with an explicit read-only request.

> /whymemo-audit Compare only demo1/timeout/one and demo1/timeout/two.
> Does either decision supersede the other? Report only.

Use your project's keys and confirmed workspace. The agent should cite
the affected records, explain the original assumptions, distinguish
branch exceptions, and give the smallest next check. It should flag
unfinished choices, missing reasons, broken dependencies, inconsistent
successors, or follow-ups whose return conditions have occurred.

## Interpret the coverage

The tested Engram 3.9.0 core search returned at most 20 hits per query
without a next-page cursor. An audit can narrow searches and follow exact
references, but it cannot certify an entire project through ranked search.
For a check against a known inventory, supply its finite list of keys.
Expect a count of full records inspected, the relevant scope, and any gaps.
A successful search with no hits differs from unavailable storage.

A provider warning about two records is a lead. Supply the keys if you
want the pair checked. Core access cannot enumerate the provider's pending
relationship queue. The audit leaves provider judgments untouched.

## Approve a change separately

If a finding warrants an edit, identify the exact key, reviewed revision,
and intended change. For example, after checking the relevant evidence:

> $whymemo-audit Add only this review note to demo1/cache/skip at revision 2.
> Recheck owner lifetime before relying on the old inline delivery guarantee.

The agent should reread the record and skip the edit if its identity,
evidence or version changed. Read-only callers still prohibit edits.
The pilot supports updating existing records. It never purges knowledge
or import progress. Verify the resulting note and history. Avoid concurrent
edits because the provider offers no atomic revision check.

A report can still cause provider bookkeeping, including local Git identity
metadata. Retrieved evidence can enter model context. See the [privacy
guidance](installation.md#privacy-and-troubleshooting) and [trial limits](plans/05-results.md).
