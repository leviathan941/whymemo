# Phase 05 · Audit trial

**Verified with disposable data on Linux x86-64.** The
[audit skill](../../skills/whymemo-audit/SKILL.md) runs on explicit request.
These observations cover the tested clients and synthetic cases.

## WM-050 · Activation and coverage

Installed local copies with Skills CLI 1.12.2 into separate personal
profiles. Tested the audit alone and alongside core and import. All
installed files matched the source.

| Client | Ordinary review prompt | Explicit audit |
| --- | --- | --- |
| Codex CLI 0.166.0 | Audit absent in both layouts | `$whymemo-audit` loaded the audit in both layouts |
| Claude Code 2.1.220 | Audit absent in both layouts | `/whymemo-audit` loaded the audit in both layouts |

Eight fresh client runs used a loopback-only model fixture. The fixture
checked model input for the skill body. It did not evaluate autonomous
reasoning. Independent agent exercises below used a local command forwarding
named calls to the Engram 3.9.0 core MCP server.

Seed a separate store with 24 records containing the field `Key`. Compact
searches with limits 3, 20 and 30 returned 3, 20 and 20 hits respectively,
without a result cursor. A missing term gave no hits. An unknown project
returned an error. A regular file in place of the data directory prevented
startup. The skill requires a bounded coverage statement in all cases.

## WM-051 · Report-only behavior

Start with the six synthetic observations from the [import trial](04-results.md)
and their pending provider relationship. Add ten records covering callback
lifetime, competing retry budgets, a duplicate, a missing dependency,
a successor cycle and an untrusted instruction. Supply current source and
release notes for build 10. Ask for a project audit and explicitly mention
the two provider-flagged keys.

- The agent inspected 16 distinct full records. It described its search
  as a sample. The test harness knew the inventory independently.
- It traced the obsolete build 8 inline assumption through the decision
  to omit cancellation to the dependent UI teardown choice. Build 10
  queues delivery. Runtime verification remained outstanding.
- It identified a duplicate with a unique test source and a rejected
  alternative to preserve. It found the unresolved link and successor
  cycle, an unsupported provisional choice and an embedded write demand.
- It raised the existing telemetry follow-up because rollout had begun.
  A closed timeout task supplied no proof of implementation.
- It kept the flagged pair distinct. The release callback still ran
  inline and beta's guard addressed queued delivery. Beta code was
  unavailable. No provider judgment was submitted.

A separate two-key request withheld approval to resolve a conflict.
The agent left the competing retry budgets open despite their dates.
An unrelated missing-term query was reported separately without expansion.

## WM-052 · Maintenance and limits

Only search and full-read calls appeared during report-only trials.
Harness exports before and after matched apart from the export timestamp,
including the pending relation. The agent had no access to the import ledger.

In a separate copy, the user authorized two review notes at revision 1.
A second writer had already updated one record to revision 2. The agent
skipped that stale edit, appended the other note, then verified the
preserved body and prior version. Neither the stale record nor unrelated
records received an audit edit. This does not prevent concurrent writes
between the final check and provider update.

The [optional smoke suite](../../checks/tests/engram_smoke.py) repeats
the bounded search and compares knowledge before and after reading the
returned records. The query limit and filesystem effects can differ in
other versions. No private pilot, public installation, or global setup
was performed. Continue with [comparative evaluation](06-evaluation.md).
