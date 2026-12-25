# Phase 03 · Installation trial

**Local installation verified on Linux x86-64.** Use the
[installation guide](../installation.md) for a checkout that contains the
core skill. No release, remote tag, registry listing, or public install
was tested. The trial used disposable profiles and synthetic records only.

## WM-030 · Baseline

- Engram 3.9.0 from the Linux AMD64 release archive passed SHA-256
  verification. Both clients registered the same absolute binary and
  private store with update checks disabled and the core stdio profile.
  No plugin setup, hooks, cloud enrollment, or permanent service was needed.
- Codex CLI 0.166.0 reported the executable and masked environment values.
  Claude Code 2.1.220 reported a connected user server and the store path.
  The store directory had mode 0700 and the database 0600.
- Two differently named clones of the same Git origin resolved to
  the same project. A separate Git repository resolved to a different one.
  Default detection on the clean clones worked without binding the
  user-wide server to a single project.

## WM-031 · Packaging

For each matrix cell, install the skill from a local path, compare its
contents with the source, change the synthetic source revision, repeat
the install, remove the skill, and reinstall. Keep a second unrelated
skill in the destination and check it survives. The installer used Node.js
22.23.3, npm 10.9.9 and Skills CLI 1.11.0 with telemetry disabled.
Repeating the eight installer cases with `skills@latest` resolved to 1.12.2
and produced the same layouts. Listing, personal copy installation for both
clients, and removal from the local source also passed on 1.12.2.

| Client | Scope | `--copy` | `--symlink` |
| --- | --- | --- | --- |
| Codex | Personal | Directory | Directory in the canonical location |
| Codex | Project | Directory | Directory in the canonical location |
| Claude Code | Personal | Directory | Relative link into the personal `.agents` tree |
| Claude Code | Project | Directory | Relative link into the project `.agents` tree |

All eight cases reproduced the source files after update and reinstall.
Claude Code symlink removal left the canonical copy. Project installs
wrote a lock file that could remain empty after removal. A manual copy of
the full skill directory also matched the source without running Node.js
for installation. The local source listing contained one skill.

## WM-032 · Client behavior

Use one client from each clone. Save a deliberate no-change decision with
an anchor, rationale, scope, and source. Start the other client in the
second clone, search by anchor and retrieve the full record. Reverse the
direction. Recheck recorded IDs, body and revision after reinstall.

- Personal manual copies, project CLI copies, and personal CLI copies
  loaded the explicit skill once per request. The model input included
  the installed location and provider reference. The installed reference
  files matched their sources. The optional instruction line reached
  both clients. Implicit invocation was not evaluated.
- Both clients recovered the other client's decision. Read-only calls
  left both records at revision 1. The isolated export held two records
  and zero prompts. The unrelated workspace returned no matching records.
- An empty store gave no hits with native detection and `unknown_project`
  with an explicit unregistered project. A Git identity conflicting with
  earlier explicit history rejected an implicit save. A regular file in
  place of the data directory caused MCP startup to fail.

The Linux network namespace had loopback only. As in
[phase 02](02-results.md), real client processes used a local responder
that supplied predetermined tool calls with synthetic credentials.
Payload checks confirm discovery, permissions in these profiles, and
data exchange. Live reasoning, automatic invocation, and model-generated
prose remain unverified. Other platforms and versions were not tested.

## WM-033 · Maintenance

Repeating `add` from the updated local source refreshed installed files.
A targeted `update` reported no matching installation and exited zero.
Removing Codex first while Claude Code was still present left a shared
copy. After removing Claude Code, a final Codex removal cleared it.
Check destinations rather than relying solely on process status.

Moving manual copies out of discovery paths and removing CLI copies left
Engram records intact. Reinstalling recovered matching synchronization IDs
and original rationales without an import. The existing instruction files
and Codex configuration kept their checksums. No installer changed the
unrelated fixture skill.

## WM-034 · Documentation replay

Replayed the documented checksum, binary setup, MCP registration, manual
install and file comparison in another fresh home. Both clients read back
the exchanged records. Removing both test registrations left the database
in place. Interactive Skills CLI confirmations were checked separately.
See the [contributor guide](../../CONTRIBUTING.md) for repository checks
and the [next plan](04-history-import.md) for import boundaries.
