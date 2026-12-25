# Phase 03 · Installation and documentation

**Status — verified locally.** See the [installation trial](03-results.md),
[user guide](../installation.md), and [next plan](04-history-import.md).

Start from the [core pilot results](02-results.md).
Use disposable profiles and synthetic stores. Test a local source before
any public release. Keep real user configuration unchanged.

## WM-030 · Provider prerequisites

- [x] Document how to obtain and verify Engram, the supported baseline,
  storage permissions, update checks, and prompt capture policy.
- [x] Show the smallest standalone core MCP setup for each client.
  Verify the logical project in two checkouts and an unrelated workspace.
- [x] Separate verified platform combinations from untested ones.

**Acceptance.** A new user can identify the selected binary, data directory,
project, and available tools without enabling hooks or cloud sync.

## WM-031 · Install the skill

- [x] Test a manual copy without Node.js and the Skills CLI from local
  source. Verify per-project and personal installs, including copy and
  symlink behavior, in clean profiles.
- [x] For Codex, invoke `$whymemo` outside the source checkout. Verify
  references resolve and that only one copy is discovered.
- [x] For Claude Code, repeat with `/whymemo`. Verify permissions and
  the paths used to resolve references.

**Acceptance.** Record the exact working commands and versions per client.
Leave remote repository and tag checks for authorized distribution.

## WM-032 · First use

- [x] Document explicit invocation first and optional automatic use through
  short, separate user instructions for Codex and Claude Code.
- [x] Save a deliberate no-change decision. Start another session in a
  second clone, recover it, and verify a read-only reply.
- [x] Check an unavailable provider, an empty project, and conflicting
  workspace settings. Explain recovery without silently changing scope.

**Acceptance.** The user can distinguish a successful lookup, an empty
result, and a configuration error. Existing instructions remain intact.

## WM-033 · Update and remove

- [x] Verify updates and removal of the skill alone in both clients.
  Check for duplicates and dangling links.
- [x] Verify records survive removal and reinstall. Document data ownership
  separately from installer actions and provider upgrades.

**Acceptance.** After reinstall, the original record and rationale are
available without re-import. Unrelated skills and settings are unchanged.

## WM-034 · Documentation trial

- [x] Write the README quick start and detailed setup and troubleshooting
  instructions from verified steps. Prepare the contributor guide using
  the actual development workflow.
- [x] Follow the published instructions from scratch with each client.
  Record manual prerequisites, missing access, and any unverified behavior.
- [x] Rerun the repository checks. Update the roadmap and prepare the next
  plan for explicit history import.

**Acceptance.** Report evidence separately for installation, client tool
execution, and autonomous use. Do not treat a scripted model as proof of
autonomous behavior.
