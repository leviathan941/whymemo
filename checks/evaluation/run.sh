#!/usr/bin/env bash
# Run only disposable, scripted client sessions. No external model requests.
set -euo pipefail
umask 077
cd "$(dirname "$0")/../.."
mkdir -p .local
trial=$(mktemp -d "$PWD/.local/evaluation.XXXXXXXX")
trap 'printf "Local artifacts: %s\n" "$trial" >&2' EXIT
codex_dir=$(dirname "$(realpath "$(command -v codex)")")
bwrap --unshare-all --die-with-parent --clearenv --setenv PATH /usr/bin:/bin \
  --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/lib /lib \
  --symlink usr/lib64 /lib64 --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind "$codex_dir/codex" /tools/codex/codex \
  --ro-bind "$codex_dir/codex-exec-server" /tools/codex/codex-exec-server \
  --ro-bind "$codex_dir/codex-code-mode-host" /tools/codex/codex-code-mode-host \
  --ro-bind "$(realpath "$(command -v claude)")" /tools/claude \
  --ro-bind "$(command -v node)" /tools/node \
  --ro-bind "$(realpath "${WHYMEMO_ENGRAM:?Set WHYMEMO_ENGRAM to the test binary}")" /tools/engram \
  --ro-bind "$PWD/checks/evaluation" /evaluation --ro-bind "$PWD/skills" /skills \
  --bind "$trial" /trial --chdir /trial /tools/node /evaluation/transport.mjs
