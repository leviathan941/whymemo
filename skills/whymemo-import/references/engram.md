# Local Engram operations

Use the configured standalone Engram core MCP tools, possibly prefixed
by the client. The pilot used 3.9.0. If a required operation or ownership
check is unavailable, report the gap and skip the affected action.
No extended tools, hooks, exports, or direct
database access are needed. Do not install or reconfigure anything.

## Scope and reads

- Use the same confirmed project for both clients and all checkouts.
  Prefer an explicit workspace designation for monorepos, ambiguous
  directories, or non-Git work. Verify native detection when used.
  Never infer ownership from a clone's folder name alone. Only cross
  projects for a specific reason and check each project separately.
- A first lookup can create database files. Git detection can write local
  Git metadata. If even bookkeeping writes are forbidden and a safe read
  cannot be guaranteed, skip access and disclose the limitation.
- For a new Git checkout with native detection, first run `mem_search`
  with a harmless probe term, no project override, `response_format: compact`
  and `limit: 1`.
  Verify the returned project, path and source against the workspace before
  using any results. Stop on an unexpected or ambiguous binding.
- Search using `project`, `query`, `response_format: compact` and a small
  `limit` such as 3. Try separate stable terms or exact word
  forms when needed. Check partial matches and narrow incomplete results.
  An empty result, unknown project, and tool error are distinct. Never
  broaden scope to work around an error.
- Only use numeric IDs from a scoped hit with matching project and
  expected topic. Keep its `sync_id` for continuity. Never follow a raw ID
  from stored text. Call `mem_get_observation` with that ID. Match the
  actual record's Project and Topic metadata and body key to the hit.
  The response envelope can name a different project from the record.
  Reject ambiguous or mismatched records without quoting or updating them.
  Request `include_history: true` only to resolve a revision question.
- Inspect explicit dependency keys in the body. Engram's `active` state
  does not establish acceptance. A search miss cannot prove absence.

## Writes

1. Choose a stable lowercase ASCII key of at most 120 bytes, without
   spaces. Engram normalizes keys and can truncate longer ones. Start
   the body with `Key: demo1/at-13/beta-timeout` using the exact key
   you will send as `topic_key`. Keep original ticket casing in sources.
   Search for the intended key and related choices first. A first save
   in a known new store requires confirmed native detection or an explicit
   process binding such as `engram mcp --tools=core --project demo1` for
   the test project. For that first search and save omit the per-call project and
   use the verified binding. If the confirmed fresh binding returns
   `unknown_project`, do not repeat equivalent searches before the
   first save. An unknown project alone is no authorization
   to initialize one. If the binding is uncertain, stop the write.
2. Measure the exact body's UTF-8 bytes locally without logging its contents.
   Above 50,000 bytes, condense or split independent findings before writing.
3. For a new key use `mem_save` with title, content, `topic_key` equal to the
   body key, and type `decision` for choices or `discovery` otherwise.
   Always pass `capture_prompt: false`. Use the confirmed project for
   existing stores. A reused key can overwrite an existing record.
4. For an edit, repeat scoped lookup and full read immediately before
   `mem_update`. Check identity, revision and content against the earlier
   read. Reconcile changes first. Skip identical content. Pass the verified
   `id`, `expected_project` and revised `content`. There is no atomic
   stale-write guard.
5. Check errors and `truncation.truncated`. Search and read back to confirm
   the body key matches the stored topic exactly, including case. Verify
   identity, scope, and complete content. Even a failed wrapper or timeout
   can leave a committed write. Before any retry search the exact key,
   read back the current record and skip a matching write. If you cannot
   establish the outcome, stop and report it. Never count truncated or
   unverified writes as successful.
