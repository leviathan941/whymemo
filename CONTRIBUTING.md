# Contributing to WhyMemo

Read the [repository instructions](AGENTS.md) and [roadmap](docs/roadmap.md).
Track work in the phase plans under `docs/plans/`.
The project uses the [Apache License 2.0](LICENSE).

## Run the repository checks

From a fresh clone, use Git and Python 3.11 or later with `venv` and pip.
Run these commands from the repository root on Linux or macOS.

```sh
python3 -m venv .local/venv
.local/venv/bin/python -m pip install -r checks/requirements.txt
.local/venv/bin/python -B -m unittest discover -s checks/tests -v
```

On Windows use `py -3.11` to create the environment and
`.local\venv\Scripts\python.exe` for the other commands. The dependency
installation fetches the Markdown parser and a pinned revision of the
[Agent Skills reference validator](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref).
The checks run locally without Engram, model access, or personal credentials.

[CI](.github/workflows/ci.yml) runs the same checks on Ubuntu. They cover
tracked and non-ignored new files, trailing whitespace in Markdown, Python,
YAML and text files, and local Markdown link and image paths. They skip
remote URLs, heading fragments, and examples inside fenced code blocks.

The suite creates disposable synthetic skill directories under `.local/`.
It validates the packaged skills and exercises the import ledger in temporary
homes. For import and audit it checks Claude Code's `disable-model-invocation`
extension separately before passing the remaining metadata to `skills-ref`.
It also verifies the Codex opt-in policy. Standalone generic validators
may reject the Claude-specific field. A missing production skill
message now warrants investigation. These checks do not install anything
in an agent profile.

## Package resources

Keep each distributable skill in its own directory under `skills/` with
a matching lowercase name and a `SKILL.md` manifest. Place bundled resources
inside that directory. Use relative Markdown links for required files.
In skill documents, standalone inline code paths starting with
`references/`, `scripts/`, or `assets/` are also checked relative to the
document. Link a script separately if a code block shows its command line.

The check copies each skill into a separate temporary directory without
ignored files or siblings. Symlinks within the package are unsupported.
This catches links that only work in a development checkout. For a packaging change,
repeat the [local installation trial](docs/plans/03-results.md) with a
disposable user profile and a checkout outside the source tree. Compare
the installed files after updating. Verify that removing the skill
preserves the records and unrelated client settings.

## Optional Engram smoke test

On Linux, point `WHYMEMO_ENGRAM` at a verified
[Engram 3.9.0 binary](docs/plans/00-results.md). Run this separately from CI.

```sh
WHYMEMO_ENGRAM=/absolute/path/to/engram \
  .local/venv/bin/python -B -m unittest discover -s checks/tests -p engram_smoke.py -v
```

The test creates a disposable home and database, checks the reported
database location, disables update checks, and starts a standalone stdio
server. It saves a synthetic decision, searches for it, checks the owner
and full body, then updates it and verifies the earlier version. It stops
the server and removes its temporary directory. Additional tests cover
interrupted import, wrong project updates, stale reads, size limits,
and bounded audit reads against a disposable store. The suite does not
configure clients or exercise live models.

## Before submitting

For changes affecting client context or retrieval, see the optional
[synthetic comparison](checks/evaluation/README.md). Its isolated runner
measures client requests and scripted calls. It does not grade live models.

Update the matching plan and user documentation. Include the checks you ran
and the client versions you tested. Distinguish scripted tool execution from
observed model behavior. Never publish personal memory or client profiles.

Keep logs, caches, downloaded tools, and diagnostic exports in `.local/`.
Report skipped platforms and any gaps in verification with your changes.
