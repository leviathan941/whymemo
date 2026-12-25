# Import progress and recovery

Use Python 3.11+ and the bundled [ledger](../scripts/ledger.py). Run
`python3 -B scripts/ledger.py` relative to the installed skill directory
with one JSON request on standard input. No external packages are required.
Never put source bodies into shell arguments, logs, or temporary transcripts.
If private stdin is unavailable, supply only opaque metadata. Without a
trustworthy revision or content digest, report candidates and the missing
boundary. Leave writes and checkpoints pending for that material.

## Check

Use a stable store label for the local data set, the confirmed project,
and a client-qualified opaque source ID. Reuse these across checkouts.
Change the store label when replacing a database. Use a new source ID
for a separately scoped excerpt. Never use titles or private paths.

```json
{"op":"check","store":"pilot","project":"demo1","source":"codex:thread-7","units":[{"id":"turn-9","revision":"r3"}]}
```

Pass only known ranges. Use a reliable immutable revision or a digest of
the exact range. Alternatively supply `text` instead of `revision` through
a trusted local pipe to fingerprint content. Use the same method each run.
Check the returned unit IDs and states. No omitted unit advances.

- `skip` means this version was completed, including an empty result.
- `inspect` needs extraction. Reconcile any `previous` keys after edits.
- `resume` means a save might have succeeded. Check every `planned` key
  in Engram before attempting a write. Preserve previous evidence.

## Stage and finish

Keep one writer per source. After checking matches and conflicts, use the
returned ticket for that exact unit. Stage technical keys only, never
content or personal identifiers. Keys use ASCII letters, digits, dot,
slash, underscore and hyphen and begin alphanumerically. Respect the
provider's stricter key limits before staging.

```json
{"op":"stage","ticket":"returned-ticket","keys":["demo1/queue/release"]}
```

Only after staging succeeds, reconcile each key and verify the full
provider result. Reuse a matching record after interruption. Never repeat
an identical save. Recheck mutable sources before completion. Finish with
the same keys after every outcome is verified.

```json
{"op":"finish","ticket":"returned-ticket","keys":["demo1/queue/release"]}
```

For no findings pass `keys: []` in both calls. Stale tickets, conflicting
keys, provider errors or partial reads require reconciliation. Do not
force completion. The ledger cannot verify remote effects or coordinate
concurrent agents writing to Engram.

The private local file `~/.whymemo/imports.sqlite3` holds digests, tickets,
technical record keys, status and timestamps. It contains no source text.
Use a private, non-symlinked directory. On POSIX, group or other access
to the directory or database stops the operation.
If unavailable, report the gap before writing. If lost, reconcile the
provider first and rebuild checkpoints from authorized material only.
