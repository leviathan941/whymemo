# Phase 01 · Foundation

**Status — planned.** [Phase 00](00-results.md) established that standalone
Engram MCP can support a core pilot. The next step is to make the tested
assumptions explicit and repeatable before building the skill.

## WM-010 · Repository baseline

- [ ] Review the existing contributor guide, README, license, local artifact
  exclusions, and roadmap against the current [specification](../specification.md).
- [ ] Define how contributors run checks in a fresh clone. Keep test homes,
  logs, credentials, and databases outside installable resources.
- [ ] Document where independent skills keep their references and scripts.
  Avoid dependencies on files that a single-skill install would omit.

**Acceptance.** A contributor can identify the current phase, verify public
documents, and distinguish planned features from available functionality.

## WM-011 · Architecture and provider contract

- [ ] Document the shared decision policy separately from the Engram 3.9.0
  mapping. Record the core stdio prerequisites and optional extended tools.
- [ ] Specify how both clients resolve one project across checkouts, handle
  a first save, verify owners on full reads, and reject mismatches.
- [ ] Define synthetic examples for distinct branch decisions, dependency
  references, explicit prompt capture opt-out, identical writes, oversized
  records, stale edits, and unavailable memory.
- [ ] Describe when to use a scoped search, a full read with optional history,
  or a manual diagnostic. Include the known read-side filesystem effects.
- [ ] Document what has been tested on Linux and what remains unverified
  for other platforms, agent versions, and real model sessions.

**Acceptance.** An implementer can derive the core scenarios from the
contract without relying on private experiment files or a provider fork.

## WM-012 · Automated checks

- [ ] Add local checks and a GitHub Actions workflow for Markdown links,
  whitespace, and synthetic fixture integrity. Keep the checks independent
  of personal accounts and live model credentials.
- [ ] Select and pin an Agent Skills validator. Exercise it with valid and
  intentionally invalid test fixtures. Check resource paths relative to an
  isolated skill copy.
- [ ] Verify that missing resources and malformed metadata fail with clear
  diagnostics. Report the absence of production skills explicitly until
  phase 02 provides the first one.
- [ ] Define an isolated provider smoke test for the documented baseline.
  Keep live client evaluation separate from credential-free CI.

**Acceptance.** Run the same checks locally and in CI where available.
Record skipped environments and distinguish fixture results from actual
installation tests.

## Exit criteria

- [ ] Link verified architecture guidance from the roadmap.
- [ ] Record check results and remaining compatibility risks.
- [ ] Detail the phase 02 core skill plan, including separate Codex and
  Claude Code scenarios. End-user setup and distribution remain later phases.
