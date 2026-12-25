# Phase 07 · Distribution readiness

**Status — prototype installation verified from GitHub.** Release preparation
and publication remain open.
Use the [evaluation findings](06-results.md) when describing support.
Publication, tags on a remote, and changes to user profiles require
separate authorization.

## WM-070 · Freeze and verify a candidate

- [ ] Select the intended release scope and commit. Check which skills a
  default collection install would include. Distinguish core support from
  experimental import and audit behavior.
- [ ] Repeat local installation, update and removal for the candidate in
  disposable profiles. Verify resource paths, explicit-only invocation,
  and preservation of records, progress and unrelated settings.
- [ ] Recheck fresh-store capture, identity normalization, uncertain retries,
  and bounded audit reporting. Record unresolved model and platform gaps.

**Acceptance.** A clean checkout reproduces checks without personal data.
State any difference between packaged behavior and the documented pilot.

## WM-071 · Review public materials

- [ ] Review license, notices, attribution, README, example sources,
  troubleshooting, compatibility matrix, and changelog.
- [ ] Check the release contents for private paths, data, credentials,
  generated logs and test homes. Review dependency pins and CI outcomes.
- [ ] Record the decision on an experimental release versus further trials.
  Keep unmeasured quality or savings claims out of release notes.

**Acceptance.** Identify an exact candidate, evidence, remaining blockers,
and a rollback procedure that preserves user data. Stop before publishing
unless the user authorizes the release.

## WM-072 · Verify authorized distribution

On Linux, Skills CLI 1.12.2 with telemetry disabled listed all three skills
from the public default branch at `e6eca12`. In fresh
Codex and Claude Code profiles, both core-only and full-set personal installs
with `--copy` matched the source files. This checked package contents only.
Repeat for the release tag after authorization.

- [ ] After authorization, publish only the agreed revision and tag.
  Verify GitHub release contents, Skills CLI listing, selected and complete
  installs, tag pinning, and removal from a fresh environment.
- [ ] Document verified public commands and check catalog discoverability
  separately from installation. Do not generate artificial usage.
- [ ] Evaluate native plugin packaging as a later decision.

**Acceptance.** Record the release URL and per-client evidence. If access
is unavailable, report the exact unverified operation.
