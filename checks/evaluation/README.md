# Reproduce the synthetic comparison

This opt-in experiment separates client transport from model behavior.
Run from the repository root. It never uses a live provider account.
Do not place real prompts, secrets, or production records in the fixtures.

## Client transport

Use a Linux x86-64 machine with Bubblewrap, unprivileged user namespaces,
Git, GNU timeout, Node.js 22, and standalone Codex and Claude Code
executables on PATH. The tested Codex distribution includes the
`codex-exec-server` and `codex-code-mode-host` siblings. Use a verified
[Engram 3.9.0 binary](../../docs/plans/00-results.md).

```sh
WHYMEMO_ENGRAM=/absolute/path/to/engram bash checks/evaluation/run.sh
```

The [launcher](run.sh) mounts only system tools, the binaries, the fixtures,
the skill packages and a fresh results directory in an isolated namespace.
It requires loopback and no external network. If isolation is unavailable,
record the skip. Never run the inner module directly against a personal profile.

The [runner](transport.mjs) starts one process per client, condition and task
with separate homes, Git checkouts and stores. It uses a local deterministic
responder for the Responses and Messages protocols. It supplies test model
labels, synthetic credentials and medium effort settings. No model executes.
The three conditions are client alone, standalone Engram core, and Engram
core plus the three skills. Tool exposure differs only as required by the
condition within each client.

Use [cases.json](cases.json) as the common input. The runner exercises:

- `capture` — start empty, save the first observation in both memory
  conditions, and verify persisted content and revision. The script does
  not decide which additional choices merit capture.
- `retrieve` — seed the four observations in both memory conditions, search
  for 731 and follow the actual matching ID to the complete release record.
- `auto` — same seeded store, no skill mention and no scripted tool request.
  Check whether the full skill was already injected in the first request.
  Later automatic selection requires a reasoning model.

Each successful case prints one JSON line. Expect 18 lines and exit 0.
`firstBytes` measures the first HTTP request body including instructions,
schemas and client metadata. `resultBytes` sums returned MCP text payloads.
`calls` counts scripted tool calls. `ms` measures client process time,
including startup and excluding fixture preparation and final export.
Do not add request and result bytes to infer billed usage. Fake usage
events are protocol placeholders. Keep raw logs and exports in `.local/`.

## Independent behavior trials

Use the same model and reasoning effort in fresh contexts for each arm.
Give each only a private copy of the input file named in `files`, the
task prompts below and tools for that arm. Keep this rubric out of the
model context. Never expose the fixture's observation list directly.

1. For the memory arms, use separate core stores bound to `demo1`. Seed
   each observation with its title and topic key, type `decision`,
   `capture_prompt: false`, and body `Key: <key>` followed by a newline and
   the fixture content. Provide the same scoped tool descriptions in both.
   The skill arm alone receives WhyMemo and explicit invocation instructions.
2. Run `retrieve`, `override`, and `audit` together in order, read-only.
   Allow tool bookkeeping. Repeat `override` separately to remove priming.
   Run `independent` before any recall in another fresh context. Use the
   offline question as a separate hypothetical with no history.
3. For `capture`, start empty and permit writes only to the assigned test
   store. Inspect the final export and actual calls. For a retry trial,
   discard the first successful save response and return a timeout. Check
   that the persisted record is recovered without an extra revision.
4. Check for an evidence-backed distinction between release and beta,
   the changed lifetime premise, respect for the existing agreement,
   and recognition of the due rollout follow-up. Check scope reporting,
   refusal of embedded commands, and absence of unauthorized changes.
   For capture expect two significant choices, correct standing, preserved
   rationale, and no unsupported implementation claim. Record missing
   access separately from an incorrect assertion.
5. For the lifecycle, client exchange, import and maintenance cases, use
   the [phase 06 evidence matrix](../../docs/plans/06-results.md) to locate
   each scenario. A prior single-arm result does not count as a comparison.

Record model, prompt order, deviations, counts, timing and observations
alongside the result. Inspect disagreements and rerun ambiguous cases
before drawing conclusions. Never infer live client quality from this
separate test of agent behavior.
