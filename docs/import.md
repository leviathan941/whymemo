# Import selected engineering history

`whymemo-import` runs on explicit request. It extracts reusable decisions
and evidence from the material you select. It can run without the core
skill. The core skill never starts an import during routine recall.

## Install

[Connect Engram](installation.md#connect-engram) and provide Python 3.11+
with SQLite for local progress tracking. No third-party Python packages
are needed. From the local WhyMemo checkout, choose your client.

```sh
# Codex
DISABLE_TELEMETRY=1 npx skills@latest add "$PWD" --skill whymemo-import -a codex -g --copy

# Claude Code
DISABLE_TELEMETRY=1 npx skills@latest add "$PWD" --skill whymemo-import -a claude-code -g --copy
```

To install both skills, replace `--skill whymemo-import` with
`--skill whymemo whymemo-import`. For a [manual copy](installation.md#manual-copy)
keep the entire import directory, especially the invocation policy and
progress script. The client needs permission to run that script and write
its private ledger. Preview mode skips both ledger and knowledge writes.

## Choose a source

Use `$whymemo-import` in Codex or `/whymemo-import` in Claude Code.
Start in the intended project. For a first trial, use a test store and
an invented example.

> $whymemo-import Preview only. Use this excerpt for project demo1.
> AT-12, release, comment 9. We agreed to retain inline callbacks because
> the caller owns the receiver until return. Revisit if delivery is queued.

For a repeatable import, identify the source, complete units and versions.
The store label is a stable local name for the verified data set.

> /whymemo-import Import this supplied excerpt into project demo1, store
> pilot, source demo:review, unit comment-9 revision 1. AT-12 on release.
> On March 2, 2026 the author and reviewer agreed to keep inline callbacks.
> The caller retains the receiver until return. Revisit if delivery is queued.

Repeat the request unchanged. The importer should skip the completed unit.
If the text changes, change its revision. Keep keys stable when adding
another unit to a continuing source. Do not reuse one revision for different
content. When reliable revisions are absent, use a digest of the exact
material. Without a reliable boundary the importer can only report candidates.

You can also explicitly select the visible part of the current conversation,
specific available chats, or a bounded search such as discussions of AT-12
in this project. A host must provide authorized history tools to search
other chats. If those tools are missing, supply the relevant text or a
file. [Client trials](plans/04-results.md) did not establish general access
to chat archives. The skill does not scrape private client files.

## Progress and recovery

The agent evaluates evidence and writes knowledge to Engram. A separate
local SQLite ledger at `~/.whymemo/imports.sqlite3` tracks work across
checkouts. It stores fingerprints, technical record keys, tickets, status,
and timestamps. Use opaque identifiers. Keys can reveal project details.
Keep the directory private and outside repositories and cloud sync.
On POSIX the directory and database must be accessible only to their owner.

1. The agent checks each source unit and skips unchanged completed ones.
   A unit may cover an exchange when its messages depend on each other.
2. Before writing, it records the intended keys. After a crash it checks
   each key in Engram and reuses a matching record.
3. It marks the unit complete after verifying all results, including
   an empty result. Missing pages or unresolved disputes stay open.

Use one writer per source. After interruption, rerun with the original
scope and source identifiers. Report conflicting keys for review instead
of forcing completion. The ledger cannot enforce provider-side consistency.
If the ledger is lost, check existing records before rebuilding it.
If the store is replaced or restored to an earlier snapshot, use a fresh
store label and reconcile existing records. Uninstalling the skill preserves
both records and progress.

Only import material you can share with your agent. Summaries and excerpts
may enter the model context. Keep credentials, raw transcripts and personal
data out of records. See the [progress protocol](../skills/whymemo-import/references/progress.md)
for technical details.
