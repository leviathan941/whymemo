# Phase 06 · Comparative evaluation

**Status — synthetic comparison and private pilot complete.** See the
[results and limits](06-results.md) and [reproduction guide](../../checks/evaluation/README.md).
Matched live model runs inside both clients remain open. Checked items cover
the evidence described in the results, including prior single-arm tests.

Measure the incremental value of WhyMemo using
the [roadmap evaluation criteria](../roadmap.md#evaluation-plan).
Run Codex and Claude Code separately. Keep the synthetic trial independent
of a later, explicitly authorized private pilot.

## WM-060 · Design the comparison

- [x] Prepare equivalent clean workspaces and fresh sessions for three
  conditions per client. Use the client alone, the client with standalone
  Engram core, and the same setup with WhyMemo.
- [x] Freeze the client, model, effort, allowed actions, fixtures, and
  expected observable outcomes within each comparison. Record unavailable
  combinations. Keep evaluation criteria out of task prompts.
- [x] For retrieval, start the two memory conditions with equivalent
  evidence. For capture, start empty and replay the same decision history.
  Measure initial capture and later use separately.

**Acceptance.** Another contributor can reproduce each condition from
synthetic inputs. No run inherits another condition's state or instructions.

## WM-061 · Core scenarios

- [x] Compare unchanged review objections with genuine new failure paths,
  branch exceptions, a misleading historical instruction, and a direct
  request to overturn an accepted agreement.
- [x] Exercise an unfinished choice, unrelated commit, amend, stale edit,
  unavailable storage, and independent review before recall.
- [x] Verify cross-checkout retrieval and isolation from an unrelated
  project. Distinguish explicit invocation from automatic selection.

**Acceptance.** Inspect the final response, actions, and actual stored
changes. Flag incorrect reuse, unnecessary work, unsupported claims,
unapproved writes, and missed conflicts.

## WM-062 · Extensions and costs

- [x] Evaluate interrupted and repeated import, a bounded audit, due
  deferrals, and stale maintenance approval. Record unsupported operations
  separately from failed ones.
- [x] Measure tool calls, output volume, elapsed time, and available model
  usage. Report estimates with their method. Include instruction overhead.
- [x] Repeat ambiguous cases and review disagreements independently.
  Publish sanitized results per client and condition, including regressions.

**Acceptance.** Separate live model behavior from scripted transport and
manual simulations. Do not claim a benefit from an unmeasured baseline.

## WM-063 · Pilot and distribution decision

- [x] Summarize evidence for proceeding, revising, or delaying distribution.
  Identify any missing access and prerequisites for the private pilot.
- [x] Evaluate only explicitly authorized materials in a private environment.
  Keep all private data local and omit source identities from the report.
- [x] Update the roadmap and prepare phase 07 checks. Global configuration,
  external publication, and release actions require separate authorization.

**Acceptance.** Report readiness and unresolved risks for each client.
Keep the synthetic runner isolated. Personal installation and real imports
require separate authorization.
