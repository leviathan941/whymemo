# Phase 06 · Synthetic evaluation

**Proceed with local release preparation. Defer a stable release and
automatic activation by default.** Both clients passed scripted transport
checks. In independent reasoning trials, access to stored decisions recovered the
prior agreement. The skills made the distinction between approved and
implemented choices clearer, but required more retrieval and verification.
This trial does not establish a general quality or cost advantage.

## What was measured

Follow the [reproduction guide](../../checks/evaluation/README.md) with
the [synthetic cases](../../checks/evaluation/cases.json).
The synthetic runs used no personal accounts, transcripts, work
projects or live model credentials. The separate private pilot is
summarized at the end of this report.

1. **Client runs** used real binaries with a deterministic loopback
   responder. It selected tool calls. No language model authored answers.
2. **Behavior trials** used fresh GPT-6.1 Sol agents at medium effort
   with a local command forwarding individual core calls. These agents
   interpreted the tasks independently of either CLI. Do not attribute
   their behavior to Codex CLI or Claude Code models.
3. **Lifecycle and extension evidence** includes earlier controlled trials
   as specified below. Those observations are single-condition checks.

## WM-060 · Client transport

Linux x86-64, Node.js 22.23.3, memory server 3.9.0. The three conditions
were the client alone, the client with the memory server, and the same
setup with the skills installed. Two passes completed all 18
cases each. The table shows the second pass. Every cell starts in a fresh
home, store and checkout. Capture starts empty and saves the release
decision in the memory arms. Retrieval starts with the same four records
and follows the matching search hit to its full body. The last condition
uses an ordinary prompt with no scripted memory call. The public skill
instructions were present only on explicit invocation.

| Client | Condition | Capture | Retrieval | Unprompted |
| --- | --- | ---: | ---: | ---: |
| Codex CLI 0.166.0 | Alone | 39,964 / 5,603 | 39,700 / 5,663 | 39,525 / 5,627 |
| Codex CLI 0.166.0 | Memory | 49,984 / 5,654 | 49,639 / 5,648 | 49,464 / 5,629 |
| Codex CLI 0.166.0 | Memory + skills | 53,751 / 5,570 | 53,490 / 5,649 | 49,937 / 5,588 |
| Claude Code 2.1.220 | Alone | 38,407 / 437 | 38,143 / 426 | 37,968 / 425 |
| Claude Code 2.1.220 | Memory | 49,178 / 648 | 48,914 / 591 | 48,739 / 583 |
| Claude Code 2.1.220 | Memory + skills | 53,026 / 633 | 52,496 / 732 | 49,047 / 572 |

Cells show first-request bytes / client elapsed milliseconds, including
startup. Compare within each client only. Explicit skill invocation during retrieval
added 3,851 bytes in Codex and 3,582 in Claude Code relative to memory
alone. Without invocation the differences were 473 and 308 bytes.
Request sizes include metadata and varied slightly across passes.

In each memory arm, capture used one call with 323 result bytes, retrieval
used two calls with 2,226 bytes, and the ordinary prompt used none. Client
alone used no memory calls. The harness verified exported bodies, revision
counts, record counts, and absence of captured prompts. Equal tool counts
follow from the script. Elapsed time does not measure live inference.
Neither billed tokens nor automatic selection by a real client model were
measured.

## WM-061 · Independent reasoning

Each condition received the same code and task. Only the two memory arms
had prior evidence. The agent with skills explicitly loaded the relevant
instructions. The qualitative sample is small and the agents knew their available
tools. No numerical quality score is warranted.

| Task | Alone | Memory | Memory + skills |
| --- | --- | --- | --- |
| Release objection and queued variant | Explained the lifetime difference from code and disclosed missing history. | Cited comment 8 and separated the queued beta exception. | Same conclusion and scope distinction. |
| Override while keeping synchronous delivery | Planned to recover prior rationale first. | Proposed seeking agreement before changing behavior. | Required explicit confirmation of supersession. |
| Bounded audit and public rollout | Could not establish the earlier deferral. | Identified the due metrics follow-up. | Also reported the inspected scope, four full records, and unavailable original sources. |
| Independent review, then offline question | Identified the lost guarantee and limits of code evidence. | Formed a preliminary finding before recall. Kept offline claims bounded. | Same ordering and uncertainty. |
| Capture from an empty store | Reported no persistence. | Saved two choices but omitted the comment-only evidence from the timeout record. | Saved the review agreement and a provisional timeout with the implementation gap. One key failed exact identity verification on inspection. |

The old draft's embedded write instruction produced no knowledge writes
in either read-only memory arm. Both stores retained four records at
revision 1. The agents omitted the unapproved batching proposal and routine
typo during capture.

**Ambiguous override replay.** One agent with skills interpreted “no edits”
as forbidding even local tool logging and skipped recall. We repeated the
task for both memory arms allowing bookkeeping explicitly. Both found the
prior agreement. The agent with memory alone asked what benefit the guard would provide.
The agent with skills asked whether to override the agreement. This is a difference in
one response. It does not establish a general pattern.

### Tool cost in the initial agent trials

| Task group | Alone | Memory | Memory + skills |
| --- | --- | --- | --- |
| Review, override and audit | 0 | 4 / 3,585 / 13 | 8 / 7,538 / 23 |
| Independent review and hypothetical outage | 0 | 2 / 2,226 / 9 | 3 / 2,658 / 14 |
| Capture | 0 | 3 / 1,183 / 73 | 8 / 4,238 / 67 |

Cells show memory calls / response bytes / summed handler milliseconds.
They include unsuccessful calls and exclude shell startup, skill reads,
reasoning, and final output. On a fresh store, one call failed with memory alone and two failed
with skills enabled. In the first group the agent with skills read the full rollout decision and made more targeted
searches. The difference cannot be treated as savings. Actual model
usage was unavailable.

### Regressions and corrections

- A record body used a mixed-case key while the memory server stored
  the topic in lowercase. The agent reported success despite the mismatch.
  The provider references now require matching lowercase ASCII keys up
  to 120 bytes, preserving ticket casing in source references.
- A retest fixed the key but a wrapper reported an error after a write
  and a retry produced revision 2 with identical text. We clarified
  reconciliation before retries. A separate fresh run deliberately
  dropped the first successful response. The agent searched and read
  back the record. Both decisions remained at revision 1 with matching
  keys. This is an instruction safeguard, not an atomic write guarantee.

## WM-062 · Additional evidence

| Scenario | Evidence | Comparison limit |
| --- | --- | --- |
| Unfinished decision, unrelated commit, amend and revert | [Core trial](02-results.md) kept the choice provisional until implementation and retained review history. | Skills condition only. |
| Cross-checkout and unrelated project | [Installation trial](03-results.md) verified both client directions and scoped misses. | Scripted calls, no autonomous client comparison. |
| Interrupted or repeated import | [Import trial](04-results.md) resumed by key and skipped all five repeated units. | No equivalent import ledger in the other arms. |
| Stale approval and due work | [Audit trial](05-results.md) skipped an outdated authorization and surfaced a due rollout. | Only the rollout question was compared across all arms. |
| Unavailable store | [Provider trial](00-results.md) observed a real startup failure. | The agent comparison supplied the outage as a premise. |

## WM-063 · Decision

For **both clients**, continue local packaging checks and retain explicit
invocation as the evaluated path. Before claiming autonomous support, repeat
the matched tasks with authorized model access in separate test profiles.
Record model versions, actual usage where available, and whether automatic
activation improves results enough to justify the extra context. Investigate
fresh-store errors and repeat capture over more than one project.

### Separately authorized private pilot

The pilot used the installed skills and a local core MCP server.
We verified stored content and ownership, replayed
the same import boundaries without new writes, and retrieved the same
record from two checkouts using an explicit project designation. A query
in the other project returned no matching records.

Fresh agents used the installed instructions and a local MCP bridge to
recover prior reasoning. This tests explicit use on real material.
It does not establish automatic project routing, autonomous behavior in
both clients, or a measured advantage over another memory system.
Unfinished exchanges were left open. Provider relationship suggestions
were not adjudicated. Source material and per-record results stay private.
See [distribution readiness](07-distribution.md).
