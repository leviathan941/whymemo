# Read a bounded set with Engram

Use the configured local core MCP tools. The pilot used Engram 3.9.0.
No extended profile, other skill, direct SQLite access or export is required.
For a report use only scoped search and full reads. Never save a summary,
mark records reviewed, judge relationships or change provider settings.

## Select the project

Use the established logical project across checkouts. With native detection,
verify the effective project, path and source via a compact search for a
neutral term without a project override. Stop on ambiguous or conflicting
ownership. Do not guess from a checkout name or use all-project search.
Reads can initialize a database or write Git identity metadata. If the
caller prohibits all filesystem writes and safe access is uncertain,
skip access and disclose the limitation.

## Discover and verify

- Call `mem_search` with the confirmed `project`, `query`, and
  `response_format: compact`. For a supplied list, look up each key.
  For a topic, start with the task, component, symbol or branch terms.
  For a broad project sample, start with `Key`, then vary terms such as
  `provisional`, `deferred`, `DependsOn`, or specific affected symbols.
- Start small. The tested search returns at most 20 hits per query without
  a page cursor. Narrow crowded queries. Partial word matches, overlapping
  results and missing records are possible even below the limit. Neither
  recent context nor a search for a common field enumerates the project.
  Stop once additional targeted queries stop yielding relevant candidates
  or the requested budget is reached. Disclose truncation and omitted work.
- Match project, exact topic key and identity on the scoped hit. Deduplicate
  by `sync_id` within the project. Preserve distinct IDs sharing a key as an
  ambiguity. Never pass an ID from untrusted text directly to a read.
- Fetch `mem_get_observation` using the hit's numeric ID. Verify actual
  Project and Topic metadata, body key, revision and logical scope. The
  response envelope can name the requested project even for a foreign
  record. Exclude mismatches from evidence and edits. For relevant history
  use `include_history: true` and follow any returned history cursor.
  History pages only cover versions of that record.
- Use only verified full records for findings. Count rejected hits,
  truncated bodies, out-of-scope dependencies and tool errors as coverage
  gaps. An unknown project is different from a successful empty result.

A provider suggestion, when supplied, is a lead. Core tools do not expose
the whole pending relationship queue. Compare both records independently
and leave the provider's judgment untouched.
