# Phase 01 · Foundation

**Status — verified locally.** [Phase 00](00-results.md) established that
standalone Engram MCP can support a core pilot. The [architecture](../architecture.md)
records the provider contract for [phase 02](02-core-memory.md).

## WM-010 · Repository baseline

- [x] Review the repository instructions, README, license, local artifact
  exclusions, and roadmap against the current [specification](../specification.md).
- [x] Define how contributors run checks in a fresh clone. Keep test homes,
  logs, credentials, and databases outside installable resources.
- [x] Document where independent skills keep their references and scripts.
  Avoid dependencies on files that a single-skill install would omit.

**Acceptance.** A contributor can identify the current phase, verify public
documents, and distinguish planned features from available functionality.

## WM-011 · Architecture and provider contract

- [x] Document the shared decision policy separately from the Engram 3.9.0
  mapping. Record the core stdio prerequisites and optional extended tools.
- [x] Specify how both clients resolve one project across checkouts, handle
  a first save, verify owners on full reads, and reject mismatches.
- [x] Define synthetic examples for distinct branch decisions, dependency
  references, explicit prompt capture opt-out, identical writes, oversized
  records, stale edits, and unavailable memory.
- [x] Describe when to use a scoped search, a full read with optional history,
  or a manual diagnostic. Include the known read-side filesystem effects.
- [x] Document what has been tested on Linux and what remains unverified
  for other platforms, agent versions, and real model sessions.

**Acceptance.** An implementer can derive the core scenarios from the
contract without relying on private experiment files or a provider fork.

## WM-012 · Automated checks

- [x] Add local checks and a GitHub Actions workflow for Markdown links,
  whitespace, and synthetic fixture integrity. Keep the checks independent
  of personal accounts and live model credentials.
- [x] Select and pin an Agent Skills validator. Exercise it with valid and
  intentionally invalid test fixtures. Check resource paths relative to an
  isolated skill copy.
- [x] Verify that missing resources and malformed metadata fail with clear
  diagnostics. Report the absence of production skills explicitly until
  phase 02 provides the first one.
- [x] Define an isolated provider smoke test for the documented baseline.
  Keep live client evaluation separate from credential-free CI.

**Acceptance.** Run the same checks locally and in CI where available.
Record skipped environments and distinguish fixture results from actual
installation tests.

## Exit criteria

- [x] Link verified architecture guidance from the roadmap.
- [x] Record check results and remaining compatibility risks.
- [x] Detail the phase 02 core skill plan, including separate Codex and
  Claude Code scenarios. End-user setup and distribution remain later phases.

## Verification record

- The [repository checks](../../AGENTS.md#verification) were exercised on
  Linux x86-64 with Python 3.11 in the working tree and in a clean Git copy
  with a fresh virtual environment. All seven repository tests passed.
- The [workflow](../../.github/workflows/ci.yml) uses the same command.
  Hosted GitHub Actions has not run on these changes. Other platforms and
  Python versions remain unverified.
- The synthetic tests cover an isolated valid skill, invalid metadata,
  a missing manifest, missing resources, checkout-only references, and
  Markdown diagnostics. No production skill was present or installed.
- The separate [smoke test](../../checks/tests/engram_smoke.py) passed
  against Engram 3.9.0 with a disposable store. It verifies a save, scoped
  lookup, full read, update, and prior version. Client behavior with real
  models remains unverified. Project ownership and concurrent updates still
  require the safeguards described in the architecture.
