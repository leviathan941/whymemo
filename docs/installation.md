# Install WhyMemo

For a personal installation from GitHub, follow the
[quick start](../README.md#quick-start). This guide covers Engram setup,
local checkouts, manual copies, and troubleshooting.

The pilot uses self-contained skills and one private Engram store. Installing
the skill makes the instructions available to a client. Connecting Engram
lets that client retrieve and save decisions. Both steps are necessary.

These commands target a fresh Linux x86-64 setup. The [installation trial](plans/03-results.md)
used Codex CLI 0.166.0 and Claude Code 2.1.220. Use either
client or both. [GitHub installation checks](plans/07-distribution.md)
covered personal copies from `main`. Tagged releases, macOS, and Windows
remain unverified. Start with a synthetic project and normal client permissions.

## Connect Engram

For a fresh install, use the [latest stable Engram release](https://github.com/Gentleman-Programming/engram/releases/latest).
WhyMemo uses the standalone core MCP tools. Check the [tested versions](plans/03-results.md)
and try the two-session example on disposable data before using a newer
release with real records. No minimum version has been established.

### Obtain the binary

If you already use Engram, inspect your existing server and data location
first. Do not register a second copy, overwrite a binary, or open a newer
database with an older release. The following example sets aside a separate
store for the pilot.

Run this in an empty directory with `curl`, `awk`, `sha256sum`, and `tar`.
Resolve the release tag once so the archive and checksum come from the
same release even if a new version appears during the download.

```sh
(
  set -eu
  releases=https://github.com/Gentleman-Programming/engram/releases
  url=$(curl -fsSL -o /dev/null -w '%{url_effective}' "$releases/latest")
  tag=${url##*/}
  archive="engram_${tag#v}_linux_amd64.tar.gz"
  echo "Downloading Engram $tag"
  curl -fsSL "$releases/download/$tag/checksums.txt" -o checksums.txt
  curl -fsSL "$releases/download/$tag/$archive" -o "$archive"
  awk -v file="$archive" '$2 == file { print }' checksums.txt | sha256sum -c -
  tar -xzf "$archive" engram
)
```

Continue only if the checksum reports `OK` and extraction succeeds.
Choose an unused permanent binary path.
Set these variables in the same shell for the commands below.

```sh
ENGRAM="$HOME/.local/bin/engram"
STORE="$HOME/.local/share/whymemo/engram"
mkdir -p "$HOME/.local/bin"
test ! -e "$ENGRAM" && test ! -L "$ENGRAM" && install -m 755 engram "$ENGRAM"
ENGRAM_NO_UPDATE_CHECK=1 "$ENGRAM" version
ENGRAM_NO_UPDATE_CHECK=1 ENGRAM_DATA_DIR="$STORE" "$ENGRAM" stats
```

Before saving anything, verify that the version matches the downloaded
tag and the reported database path is `$STORE/engram.db`. The test directory had mode 0700
and its database 0600. Use a private local disk outside all checkouts.

### Register the server

Run the block for each client you use. These are **user-level** registrations
for standalone MCP over stdio. They follow Git project detection across
workspaces. Never bind a shared, user-level server to one fixed project.
If `engram` already exists, inspect it with the corresponding `get` command
before making changes. No hooks, daemon or cloud enrollment are needed.

**Codex CLI**

```sh
codex mcp add engram --env ENGRAM_NO_UPDATE_CHECK=1 --env ENGRAM_DATA_DIR="$STORE" \
  -- "$ENGRAM" mcp --tools=core
codex mcp get engram
```

**Claude Code**

```sh
claude mcp add --transport stdio --scope user engram \
  -e ENGRAM_NO_UPDATE_CHECK=1 ENGRAM_DATA_DIR="$STORE" \
  -- "$ENGRAM" mcp --tools=core
claude mcp get engram
```

Check the absolute binary path and `mcp --tools=core`. Codex may mask
environment values in its output. Check its configuration locally if needed.
Restart the client. The core server should expose `mem_search`,
`mem_get_observation`, `mem_save`, `mem_update`, `mem_context`, and
`mem_timeline`. Approve only calls appropriate to your task.

## Install the skill

From the WhyMemo checkout, save its absolute path for this shell.

```sh
WHYMEMO="$PWD"
test -f "$WHYMEMO/skills/whymemo/SKILL.md"
```

Use one method and one scope per client. Personal copies follow you
between checkouts. Project copies belong to the target checkout only.
A project install can create files visible to Git, including
`skills-lock.json`. Check the diff before sharing changes. Avoid installing
inside the WhyMemo source checkout when testing discovery.

### Skills CLI

The commands use the current npm `latest` tag. To reproduce the installation
checks, replace `skills@latest` with `skills@1.12.2`. The trial also covered
Skills CLI 1.11.0 with Node.js 22.23.3 and npm 10.9.9.
The first invocation can fetch the CLI from npm. To disable installer
telemetry and list the local skills, run the following in the same shell.

```sh
export DISABLE_TELEMETRY=1
npx skills@latest add "$WHYMEMO" --list
```

Expect `whymemo`, `whymemo-import`, and `whymemo-audit`. For the core skill,
run the line for each desired client. See [import](import.md) and
[audit](audit.md) for installing the optional skills separately or together.
Inspect the destination before confirming. Decline unrelated optional skills.

```sh
npx skills@latest add "$WHYMEMO" --skill whymemo -a codex -g --copy
npx skills@latest add "$WHYMEMO" --skill whymemo -a claude-code -g --copy
```

For a project install, switch to the target repository root and omit
`-g`. Keep `$WHYMEMO` pointing to the source checkout. Use `--copy` for
independent installs. With `--symlink`, Codex still used a directory
under `.agents/skills`. Claude Code linked to that directory. Neither
mode created a live link to the original source checkout.

### Manual copy

No Node.js is needed. Set `DEST` for **one** client and scope.

| Client | Personal | Project, from the target root |
| --- | --- | --- |
| Codex | `DEST="$HOME/.agents/skills"` | `DEST="$PWD/.agents/skills"` |
| Claude Code | `DEST="$HOME/.claude/skills"` | `DEST="$PWD/.claude/skills"` |

```sh
mkdir -p "$DEST"
test ! -e "$DEST/whymemo" && test ! -L "$DEST/whymemo" && \
  cp -R "$WHYMEMO/skills/whymemo" "$DEST/"
diff -r "$WHYMEMO/skills/whymemo" "$DEST/whymemo"
```

If the destination exists, inspect it before updating. A clean comparison
prints nothing. The core copy must contain the manifest and all three references.
For an optional skill replace `whymemo` in the copy commands with
`whymemo-import` or `whymemo-audit`. Keep the entire directory, including
the client policy under `agents` and all references and scripts.

## Verify the first decision

Start your client from a Git clone with an unambiguous origin. Check that
WhyMemo appears once. Use `$whymemo` in Codex and `/whymemo` in Claude Code.
Try the [two-session example](../README.md#quick-start). Confirm the project
reported by a compact search without an override before the first save.
Both clients should see the same logical project in different clones.
A fresh store can return an empty result on a native lookup and
`unknown_project` on an explicit lookup. The first save uses the confirmed
native binding without an explicit per-call project.

In the second session ask for a read-only explanation. Check the original
scope, rationale, and return condition. A client exit code alone says nothing
about tool success. Inspect the search and full read. A new review should
not create or revise a record.

For non-Git or ambiguous workspaces, give a dedicated project-scoped MCP
process the same `--project NAME` in every checkout. Verify that only one
server is active. The [provider contract](architecture.md) covers ownership
checks. Workspace-specific configuration varies by client.

### Optional automatic use

Try explicit use first. If you want routine checks, merge the following
line into your existing instructions without replacing them.

- Codex, `~/.codex/AGENTS.md` — `Use whymemo on substantive engineering work. Respect read-only tasks.`
- Claude Code, `~/.claude/CLAUDE.md` — `Use whymemo on substantive engineering work. Respect read-only tasks.`

Use project instructions instead for a single project. These instructions
guide the model. They do not enforce tool selection or install hooks.

## Update and remove

For a local source, review the new checkout revision and rerun the same
`add` command with the original scope and client. Compare installed files
against the source. In the trial, `skills update whymemo` could report no
matching installation and still exit successfully.

For Skills CLI removal run the matching command. For project removal,
run from the target root without `-g`.

```sh
npx skills@latest remove whymemo -a claude-code -g
npx skills@latest remove whymemo -a codex -g
```

If removing both, remove Claude Code first. The CLI may retain a shared
copy in `.agents/skills/whymemo`. Inspect the actual directories and
symlinks before removing a remaining copy. Preserve any still used by
another client. Check the lock file and restart the client.

For a manual copy, move only the verified `whymemo` folder to a backup
outside the skill search paths. To update, repeat the manual copy and
comparison. Remove optional instruction lines you added if retiring WhyMemo.

To remove an optional skill, use its name (`whymemo-import` or
`whymemo-audit`) in the same command. Keep the importer's
[progress ledger](import.md#progress-and-recovery) for future runs.
Removing a skill leaves the MCP registration and data in place. If no other
workflow uses a server you registered here, disconnect it separately with
`codex mcp remove engram` or `claude mcp remove engram --scope user`.
Reinstalling the skill against the same store should recover the original
decision without importing it again.

## Privacy and troubleshooting

The store is local. Retrieved material still enters the client context
and may reach its model provider. Do not store secrets, personal data or
raw prompts. WhyMemo requests `capture_prompt: false` on saves. Other plugins
and client logs have their own settings. The update-check flag affects
Engram only. Project filters are unsuitable for separating untrusted users.

Deleting knowledge is a separate, deliberate operation. Verify ownership,
scope, history and retained backups before authorizing removal. Keep the
store during updates. Test Engram upgrades separately on disposable data.

| Symptom | Check |
| --- | --- |
| Skill absent or duplicated | Inspect personal and project directories, linked targets, and installed references. Restart after correcting the scope. |
| Server unavailable | Verify the binary path, core arguments, permissions, and that the store path is a directory. Continue unrelated work and report missing evidence. |
| No hits in the expected project | Check the logical project and search a known key or exact symbol. Different word forms can miss. |
| Unknown project or contradictory Git binding | Check the origin, explicit overrides and previous project designation in each clone. Pause writes until ownership is clear. Do not merge or rename stores automatically. |
| Record belongs to a different project | Reject the record, even if the response envelope names the expected project. Repeat scoped discovery. |
| Version or content differs | Check the full record and history. Reconcile concurrent edits before writing. Previews may be shortened. |
