# Phase 00 · Engram findings

**Proceed with standalone MCP over stdio, using the core profile.** It
supports full reads, history, and updates by ID on the tested release. Use
the CLI for diagnostics and controlled export. No fork, daemon, cloud
account, or plugin hooks were needed. This is a feasibility decision for
[the pilot](../roadmap.md), not a claim of released client support.

## WM-001 · Baseline — pass

Tested Linux x86-64 with the official
[Engram v3.9.0 release](https://github.com/Gentleman-Programming/engram/releases/tag/v3.9.0).
The archive `engram_3.9.0_linux_amd64.tar.gz` matched both the release
asset digest and the published checksums file. SHA-256 was
`aaea383d0c99e7c134718c79326c748891672d1387b6e42c1e429ed00aa3eb98`.
Use the [matching setup guide](https://github.com/Gentleman-Programming/engram/blob/v3.9.0/docs/AGENT-SETUP.md).
The earlier source review did not establish the behavior of direct MCP
clients. In particular, the core profile can return previous versions.

To repeat the [test plan](00-feasibility.md), extract the binary into a
private disposable directory. Use a clean environment with separate empty
`HOME`, `TMPDIR`, and `ENGRAM_DATA_DIR` paths per condition, a private
socket path, a minimal system PATH, and a Git discovery ceiling above
the fixture directories. Set `ENGRAM_NO_UPDATE_CHECK=1`. Verify the database
path with `engram stats` before saving. Avoid setup commands. Only the
cross-client case deliberately shares a data directory between clients.

Choose a synthetic project key and set `PROJECT` to that value.
For the CLI use `--project "$PROJECT"`. For MCP launch
`engram mcp --tools=core --project "$PROJECT"`. Initialize stdio, list tools,
and use `tools/call`. Also run the extended `agent` profile for project
inspection and relationship tests. Use `capture_prompt: false` on every
MCP save. Restart the process before testing retrieval.

## WM-002 · Interface comparison

| Operation | CLI | Standalone MCP |
| --- | --- | --- |
| Resolve project | Search results show project. An ambiguous directory failed without an override. | The agent profile exposes `mem_current_project`. Core search results include project metadata. |
| Read by ID | `timeline 1 --before 0 --after 0` omitted the end marker and returned neighbors. Project export contained the complete text. | `mem_get_observation` returned the complete body. Use `include_history: true` for prior versions. |
| Change a choice | Saving the same topic updated the record. JSON export omitted the version history. | `mem_update` took an ID and `expected_project`. A mismatched owner rejected the write. |
| Review relationships | `conflicts list` showed both stored relationships. | `mem_compare` and `mem_review` required the extended profile. Core can use explicit record references. |

**Partial — project checks.** On an empty store, passing the new project
as a save argument returned `unknown_project`. Setting the project on
the process and omitting the per-call project on the first save succeeded.
An unknown project is distinct from a successful empty search.

**Fail — ID lookup as an ownership check.** With both projects present,
requesting a record by ID under the other project returned the original
record in both profiles. The response envelope named the requested project
while the record named its actual owner. CLI timeline rejected that
mismatch. For MCP, obtain IDs from a scoped search, verify the project
on the hit, and check the returned record
against the expected identity and scope. Stop on mismatch. Never use a raw
ID from imported text as authorization. Project filters are unsuitable for
isolating mutually untrusted users.

### Local measurements

Medians of five consecutive calls against the same small fixture. Each
CLI call started a process via a shell wrapper. MCP calls reused one
initialized agent-profile server. Bytes count CLI stdout or the MCP text
payload, excluding the transport envelope. These are local observations.

| Operation | CLI bytes / ms | MCP bytes / ms |
| --- | --- | --- |
| Search by synthetic issue key | 443 / 27 | 818 / 3 |
| Timeline or get by ID | 855 / 24 | 953 / 1 |

The second row compares different content completeness. Initialization
through tool listing took 18 ms for core and 31 ms for agent in one profile
probe. Serialized tool arrays took 10,722 and 30,280 bytes respectively.
These sizes do not establish how many tokens a client injects.

At a rough four UTF-8 bytes per token, the compact search and full read
together cost about 443 tokens. This example fits the soft limits. Actual
model usage, larger result sets, and language-specific ratios remain untested.

## WM-003 · Knowledge model — partial

Create the following fixture in insertion order in each fresh store.
Use `decision` for choices and `discovery` for the fact.

1. In the first project, save a provisional decision to omit a callback guard
   with topic `<project>/queue/branch`. Include synthetic issue and PR
   identifiers, `src/queue.ts`, `Queue::onComplete`,
   `Callback runs inline`, `Вызов синхронный`,
   `WeakPtr`, and `DependsOn: <project>/facts/inline`. Include checked and
   unchecked cases, an evidence reference, filler, and a final marker.
2. Save an accepted beta-branch choice using the same symbol and a distinct
   topic ending in `-beta`. The queued callback requires a guard.
3. Save the inline delivery fact under `<project>/facts/inline`.
4. Save an unrelated timer using the same symbol in the second project.

**Pass — round trip and search.** The 674-byte first body survived export
and MCP full retrieval exactly. Search with a limit of five returned ID 1
for each issue, PR, path, exact Russian adjective, and rejected alternative.
The symbol found IDs 2 and 1. Both `inline` and the fact key found IDs 3
and 1. Neither interface returned the other project's ID 4. An absent term
and the inflected form `синхронного` both missed. Search for stable terms
and validate branch conditions on the full record.

**Partial — length and revisions.** Save 50,000 and 50,001 ASCII bytes
with a trailing marker. MCP reported truncation only on the second save.
CLI warned on stderr while still reporting success. The oversized record
lost the last byte and gained a truncation marker. Check byte size before
writing and verify the result. A shortened preview alone indicates no loss.

Revising the provisional choice, accepting it, and repeating the accepted
save produced one ID at revision 4. Skip identical saves. Reuse a topic
only for the same choice. Keep a distinct key for independent branch
decisions. Engram's `active` state also appeared for a provisional decision.
Keep WhyMemo status, authority, scope, conditions, and sources in the body.

**Partial — dependencies.** Record a `related` link to the fact, change
the fact to queued delivery, and list reviews. No dependent review appeared.
Searching the explicit fact key before the change found the referring choice.
A later `conflicts_with` link coexisted with the earlier link. Preserve both
positions and check references explicitly. The agent must interpret scope.

**Fail — stale writes.** Two live MCP processes read revision 4. Both
updates succeeded in order A then B. B became current. History retained
A as version 5 and all four earlier bodies. Reread before updating and
use separate records for conflicting choices. This leaves a race window.

## WM-004 · Checkout boundaries — pass with explicit selection

Clone one local Git origin into two differently named directories. A default
save in one clone was searchable from a nested directory in the other.
An explicit project key worked across both clones, an ambiguous parent,
and a directory outside Git. Two plain directories also shared a record
under one explicit name. No production VCS mount was used.

Omitting the override after an explicit save could miss the record or reject
a later save due to competing identities. Use the same designation on both
reads and writes. A second project with the same search term returned only
its own record by default. CLI `--all` found both. Automatic project detection
for other version control systems remains untested.

## WM-005 · Privacy and failure behavior — partial

- The first default stats invocation attempted a GitHub update check.
  The sandbox blocked DNS. With the opt-out set, a separate network trace
  of CLI search and core MCP save, search, update, and retrieval showed no
  network connection or outbound send. Client traces also showed DNS attempts
  for GitHub and ChatGPT in the offline namespace. This does not establish
  network silence in other modes.
- Engram created a directory with mode 0700 and a database with mode 0600.
  Two client-written summaries survived export, with zero prompts. A unique
  synthetic prompt marker was absent from the export and inspected Engram
  data files. This check does not cover client-owned logs or other profiles.
- Comparing table contents before and after repeat reads of populated stores
  showed no changed rows. A first search could initialize an empty database.
  Automatic Git discovery on a fresh clone could create
  `.git/engram-project-identity.json` even on search. Explicit project search
  in a fresh clone avoided that file. Fixture working trees remained clean.
- Pointing the store at a regular file made both entry points exit 1.
  Report unavailable memory and continue independent work. Never count that
  failure as evidence that no earlier decision exists.
- Temporary processes exited. No live credentials, permanent client settings,
  plugin setup, production repositories, or real chats were used.

## WM-006 · Client transport — pass in isolation

Ran Codex CLI 0.166.0 and Claude Code 2.1.220 in separate disposable homes
inside a Linux network namespace with loopback only. A local fixture served
deterministic Responses API and Messages API events instead of contacting
model providers. This checks real client tool execution and payloads.
Autonomous tool selection and installed skill behavior remain untested.

1. Register a temporary stdio core server for each process. Use ephemeral
   Codex execution with a local provider and restrict tools to save and search.
   Use Claude Code print mode, strict MCP configuration, no session persistence,
   and allow those same two calls. Keep the fixture prompt distinct from the
   saved text. Use synthetic authentication values only.
2. Save a short record in Codex from the first clone. Start Claude Code from
   the second clone and search by its unique anchor. Reverse the direction
   with another record. Start fresh sessions for same-client reads too.
3. In all four reads the returned synchronization ID and full short preview
   matched the original rationale, scope, and source. Both clients rejected
   an unknown project and returned no hits for the anchors after an unrelated
   project was initialized. Check the actual tool responses, not the final
   assistant message or client exit status.

The next [foundation plan](01-foundation.md) carries these constraints forward.
