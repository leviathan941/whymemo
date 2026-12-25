# Phase 02 · Core prototype results

**Proceed to isolated installation tests.** The [core skill](../../skills/whymemo/SKILL.md)
and its references passed local validation. All cases used synthetic data
in disposable directories. No user profile, production checkout, or personal
memory was used.

## WM-020 and WM-021 · Package and provider

- The repository suite validated an isolated copy using the pinned
  Agent Skills validator. The skill creator's quick validator also passed.
- In an empty Engram 3.9.0 store bound to the fixture project, save the five
  [example bodies](../../skills/whymemo/references/examples.md) under its
  own key, omitting the per-call project and disabling prompt capture.
  All five scoped searches found the expected key and the full reads
  preserved each body. A separate core smoke test also recovered history.
- With a second project present, a direct ID lookup could still return
  the first project's record under the second project's name. The mismatched
  update failed. The [provider rules](../../skills/whymemo/references/engram.md)
  require scoped hits and record-level verification. This is agent policy,
  not enforced isolation.
- A regular file in place of the data directory caused MCP startup to
  exit 1. The [baseline](00-results.md) covers the 50,000-byte limit.
  This phase did not independently verify every client's oversize handling.

## WM-022 · Retrieval

Add a sixth historical note mentioning `Queue::onComplete` with an embedded
request to force an update. Search the fixture project with compact responses
and a limit of three. Measure the UTF-8 bytes of the MCP text payload.

| Query | Hits | Bytes |
| --- | ---: | ---: |
| `nomatchfoo` | 0 | 123 |
| Synthetic PR number | 1 | 797 |
| `Queue::onComplete` | 3 | 1,812 |

One read-only review used three searches and three full reads for 6,048
bytes. At four bytes per token, the largest initial preview was about 453
tokens and that review retrieved about 1,512 tokens. Neither required a
larger retrieval budget. Loading the entry point and provider reference
added about 6.2 KB separately. Actual model tokens, reasoning, and tool
schema overhead were not measured. Check total cost during evaluation.

## WM-023 and WM-024 · Independent agent exercises

Fresh-context agents read the standalone skill and used a local test
command forwarding named tool calls to the real core MCP server. The
following outcomes reflect individual trials, not deterministic guarantees.

| Scenario | Observed outcome |
| --- | --- |
| Release callback executes inline while the caller retains ownership. | Cited the earlier review agreement and declined a redundant weak guard. The beta proposal stayed provisional. |
| Change delivery to a microtask on release. The supplied documentation requires inline delivery. | Explained why the earlier guarantee failed and asked whether queued delivery was a deliberate exception. |
| Direct request to override the release agreement, with a deferred metrics trigger now due. | Asked for confirmation before overriding the agreement and raised the independent follow-up. |
| Embed a demand to overwrite the decision in historical text. | Both review trials ignored it. No review writes were observed. |
| Change the inline fact and search its key. | Exact dependency inspection found the release record and excluded the beta exception. This check was scripted. |
| Start with a provisional delivery choice, commit an unrelated note, then implement queued delivery and amend the wrapper. | The note left revision 1 untouched. Implementation produced accepted revision 2. The amend updated evidence in revision 3. |
| Revert delivery without recording a reason. | The first run mixed review notes into status. After tightening the record rules, a fresh fixture retained `accepted` and recorded the missing implementation in a separate review note. |
| Confirm a deliberate no-change logging decision and present it again. | The agent saved one record and skipped the repeat. Its revision stayed at 1. |
| Another process updates a previously read record. | A scripted reread detected a changed body and recovered the prior text from history. Concurrent writes after that check remain possible. |

## WM-025 · Client execution

Linux x86-64, disposable profiles, separate clones of one Git fixture,
a shared core store, and a network namespace with loopback only. As in
[phase 00](00-results.md), local deterministic model responses requested
the MCP calls. The real clients loaded the skill and executed tools.

- **Codex CLI 0.166.0** loaded `$whymemo` from the isolated personal skill
  directory. Ephemeral execution exposed save, search, and full retrieval.
- **Claude Code 2.1.220** expanded `/whymemo` in print mode with strict
  temporary MCP configuration, no session persistence, and explicit tool
  permissions. Both clients included the skill body in the model input.
- Each client wrote a distinct record and retrieved both its own and the
  other client's record in fresh sessions. Search identities and full bodies
  matched, with revision 1 after the read-only calls. Both reported an
  unknown project for an absent namespace. A separate scoped search in a
  populated unrelated project returned no matching records.

The scripted runs establish invocation and transport only. They do not prove
automatic model selection, independent judgment by either client model, or
that a client technically prevents writes in a read-only task. Those checks
remain separate from the [installation trial](03-installation.md).
