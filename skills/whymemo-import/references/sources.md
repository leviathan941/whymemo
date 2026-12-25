# Source boundaries

- **Current chat.** Use only accessible turns through the user's request.
  Compaction or a missing beginning means partial coverage. Exclude the
  import's own tool calls and report.
- **Selected chats.** Follow the supplied IDs or links via authorized
  history tools. Verify project and identity. Do not expand a single-chat
  request to related conversations.
- **Related history.** Only for an explicit bounded search, follow supplied
  references first. Then match task, PR, branch, feature and distinctive
  symbols. Confirm relevance before extraction. Include archived threads
  when in scope and accessible. Keep unrelated results out of the report.
- **Supplied text.** Use the provided excerpt or authorized file directly.
  A partial excerpt covers itself only. Use a user-supplied stable label
  for a continuing source. For a one-off excerpt without a label, use its
  content digest. An edited anonymous excerpt is a new source. Reconcile
  overlapping decisions by meaning before writing.

In a Codex host exposing `list_threads` and `read_thread`, use history
mode and follow returned cursors. Check archived listings separately if
authorized. Page through turns and nested items, accounting for truncation
and unavailable outputs. Do not infer completion from page length.
A pagination cursor is not a permanent source revision.

Check actual tools in each client. Neither standalone CLI is assumed to
have a cross-chat archive API. When access is absent, name the gap and
offer to import a supplied excerpt. Never claim an empty search from a
missing capability. Do not fetch a PR or repository outside task scope.

Use stable message IDs and trustworthy revisions when available. Group
dependent turns into a complete exchange if context changes the meaning.
Check new material for corrections to earlier units. If order matters,
reconcile affected exchanges in source order using a new content fingerprint.
Keep independent units stable across page reordering. Never rely on array
offsets alone. Without trustworthy boundaries, compare accessible content
again, disclose the limitation and leave unverifiable gaps open.
