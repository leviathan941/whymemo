# WhyMemo roadmap

The [specification](specification.md) defines intended behavior. This roadmap
tracks delivery in the repository. [Phase 00](plans/00-feasibility.md)
supports proceeding with standalone Engram MCP for the pilot.
The [foundation](plans/01-foundation.md) documents the [architecture](architecture.md)
and adds [repository checks](../.github/workflows/ci.yml). The
[core skill prototype](plans/02-core-memory.md) has undergone
[isolated checks](plans/02-results.md). The [installation trial](plans/03-results.md)
covers local sources on Linux. [History import](plans/04-history-import.md)
has passed [synthetic trials](plans/04-results.md). The [explicit audit](plans/05-audit.md)
has been [tested on disposable records](plans/05-results.md).
The [synthetic comparison](plans/06-results.md) supports local
[distribution preparation](plans/07-distribution.md). A separate private
pilot verified import and recall. Matched live client evaluation remains
open. No release has shipped.

## Milestones

| Phase | Priority | Depends on | Exit criterion |
| --- | --- | --- | --- |
| 00 · Engram feasibility | P0 | Current design | Compare CLI and MCP in isolation and record a proceed, revise, or stop decision. |
| 01 · Foundation | P0 | 00 for provider choices | Document the verified architecture and compatibility baseline. CI validates skill structure, metadata, links, and resources. |
| 02 · Core memory | P0 | 00–01 | The core skill retrieves, records, and revisits decisions across checkouts using the selected interface. |
| 03 · Installation and documentation | P0 | 02 | A new user follows the README in a clean environment and recovers a decision in another session. |
| 04 · History import | P0 | 02 | Explicit import handles partial reads, retries, and continuations without duplicate knowledge. |
| 05 · Audit | P1 | 02 | An explicit audit identifies conflicts, changed assumptions, pending follow-ups, and uncertain records without automatic deletion. |
| 06 · Evaluation | P0 | 02–03 for core, then 04–05 for extensions | Compare real outcomes and context costs against baselines before enabling global use. |
| 07 · Distribution | P0 for GitHub and skills.sh, P1 for plugins | 03 and relevant 06 checks | Verify installation from the published source and release tag. Document supported agents and limitations. |

The [feasibility results](plans/00-results.md) cover transport and storage.
Evaluation and distribution repeat for each release. Core users need not wait
for import or audit.

## Client support for the first release

Both clients are P0 for the core skill. Track installation and verification
separately. A passing result in one client does not establish support in the other.

- [ ] **Codex** — verify personal and project installation, discovery of
  `$whymemo`, optional activation through `AGENTS.md`, and retrieval in a
  fresh session. Follow the [Codex skills guide](https://developers.openai.com/codex/skills/).
- [ ] **Claude Code** — verify personal and project installation, discovery of
  `/whymemo`, optional activation through `CLAUDE.md`, and retrieval in a
  fresh session. Follow the [Claude Code skills guide](https://code.claude.com/docs/en/skills).
- [x] **Shared memory** — save a decision in one client and retrieve it in
  the other from a different checkout of the same project. Repeat in reverse.
  Verify that unrelated projects stay out of default results.

Explicit invocation and instruction loading passed in both clients.
Automatic selection by live models remains open. Use the same skill
content and decision format in both clients. The [import trials](plans/04-results.md)
and [audit trials](plans/05-results.md) cover explicit-only activation
in both clients.

## Release targets

These are planning targets. No release has shipped.

| Target | Scope |
| --- | --- |
| `v0.1.0-alpha.1` | Isolated core skill trial and draft installation guide. |
| `v0.1.0` | Verified core workflow for Codex and Claude Code, GitHub release, manual installation, and Skills CLI installation. |
| `v0.2.0` | Explicit historical import with incremental progress and deduplication. |
| `v0.3.0` | Explicit audit and broader dependency review. |
| `v0.4.0` | Evaluate native Codex plugin packaging and improve setup. |
| `v1.0.0` | Stable record format, documented compatibility, and repeatable evaluation. |

## Installation and publication checklist

- [x] In phase 03, after the core prototype trial, write `CONTRIBUTING.md`
  using the verified development, packaging, and testing workflow. Link it
  from the README before the first public release.

- [x] Document supported Engram versions, installation, storage location,
  privacy settings, prerequisites, and troubleshooting on each tested platform.
- [x] Provide an English README with a realistic example, quick start, skill
  list, limitations, and links to configuration and privacy guidance.
- [x] Document explicit invocation and optional automatic activation through
  a short instruction. Preserve existing settings and avoid duplicate installs.
- [x] Validate each skill against the [Agent Skills specification](https://agentskills.io/specification).
  Test local installation, individual skills, and the complete collection
  outside the source checkout. Check packaged resources in copy and symlink modes.
- [x] Test manual installation without Node.js and global and project installs
  for both clients via the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
  using `-a codex` and `-a claude-code` separately.
  Include listing, selecting a skill and disabling installer telemetry.
- [ ] Document tag pinning after verifying the first published tag.
- [x] Verify first use across sessions, updates, removal, and preservation of
  existing records. Document data deletion separately.
- [ ] Check CI, Apache-2.0 licensing, third-party notices, synthetic examples,
  and absence of private data. Prepare release notes and a changelog.
- [ ] At authorized release time, publish a tag and GitHub Release. Verify
  installation from the public repository and tag in a fresh environment.
  Check [skills.sh discovery](https://skills.sh/docs/faq) separately.
  Catalog ranking depends on usage and is outside the release criteria.

The initial distribution does not require an npm package. Evaluate a
[Codex plugin](https://developers.openai.com/codex/plugins/) after the pilot.
Consider other agents and marketplaces only after verifying their workflows,
especially access to conversation history.

## Evaluation plan

Run the comparison separately in Codex and Claude Code. For each client,
run the same tasks in fresh sessions with the client alone, with Engram,
and with Engram plus WhyMemo. Keep the model, fixtures, allowed tools, and
initial evidence comparable within each client. Separate the cost of initial
knowledge capture from later retrieval.

Check repeat objections, legitimate reconsideration, project isolation,
provisional choices, branch differences, independent review, unavailable
memory, and instructions embedded in records. Include a commit with no
decision, an amend that changes a decision, and two agents editing the same
topic. Add interrupted import, repeated import, and audit cases when available.

Record correct retrieval, missed decisions, inappropriate reuse, redundant
work, unnecessary records, approximate context volume, and elapsed time.
Document uncertainty and regressions alongside improvements.

Use synthetic fixtures first. For private pilots, use only explicitly
authorized sources. Keep private materials local. Report aggregate findings
without project names, source identifiers, or excerpts. Evaluate the pilot
before proposing changes to global instructions or existing consumer skills.

## Tracking

Keep stable task IDs and acceptance evidence in each phase plan. Record
changes in scope here. Use GitHub Issues for external feedback when useful.
Create the next detailed plan once its prerequisite findings are available.
