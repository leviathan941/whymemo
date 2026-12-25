# Working on WhyMemo

These instructions apply to contributors and agents working in this
repository. Keep end-user activation instructions separate from this file.

## Plan work in the repository

1. Read the [roadmap](docs/roadmap.md), the relevant sections of the
   [specification](docs/specification.md), and the current phase plan.
   Check the working tree and preserve unrelated changes.
2. Use Markdown plans for internal tracking. Reserve GitHub Issues for
   external reports and proposals. Detail the next phase when its inputs
   are available. Link requirements instead of copying them into each plan.
3. Keep task IDs stable. Record progress, blockers, and deviations in the
   phase plan. Check off work only after verifying its acceptance criteria.
   Update the roadmap when a milestone changes state.
4. Include plan updates in the same commit as the work they describe.
   A plan describes scope and dependencies. It grants no permission to
   publish, install software, or change user settings.

## Design and writing

- Write public documentation, skills, code comments, and commits in English.
  Skills should respect the user's language.
- Keep knowledge rules independent of the storage provider and consuming
  skills. Isolate Engram commands and field mappings. Use public interfaces.
  Avoid a general adapter framework until a second backend is needed.
- Keep project-specific configuration out of the public distribution.
  Use synthetic examples and fixtures. Keep local-only files in `.local/`
  at the repository root and out of commits.
- Keep each installable skill self-contained. Document prerequisites and
  verify resource paths from an installed copy outside the checkout.
- Use scripts for deterministic operations. Leave interpretation of evidence
  to the agent. Prefer the smallest change that satisfies the current task.

## Verification

- For documentation, check links, terminology, release claims, task status,
  and whitespace. Review the full diff, including new files.
- For executable changes, add focused tests for observable behavior and
  failure cases. Run the checks specified in the phase plan. Report what
  passed, what was skipped, and why.
- Use isolated storage and configuration for experiments. Never use personal
  memory as a test database. Keep real conversations, identifiers, private
  paths, credentials, and raw logs out of examples, CI, and published results.
- Document user-visible changes with the corresponding work. Distinguish
  verified support from proposed behavior and known limitations.
