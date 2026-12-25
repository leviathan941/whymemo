# WhyMemo

Engineering memory for AI coding agents. Preserve decisions, rejected
alternatives, and the reasoning behind them across sessions and checkouts.

> [!IMPORTANT]
> **Experimental prototype.** Installing from GitHub pulls the current
> `main` branch. Skill behavior, setup, and record formats may change
> without backward compatibility. Use a separate [Engram](https://github.com/Gentleman-Programming/engram)
> store while evaluating WhyMemo. Tested on Linux with Codex CLI and Claude Code.

| Skill | When to use it |
| --- | --- |
| [whymemo](skills/whymemo/SKILL.md) | Recall a decision, check its assumptions, or preserve a significant choice. |
| [whymemo-import](docs/import.md) | Explicitly import selected conversations or supplied material. Requires Python 3.11+ for progress tracking. |
| [whymemo-audit](docs/audit.md) | Check existing decisions for changed assumptions, conflicts, and due follow-ups. Reports only by default. |

## What should an agent remember?

Imagine a reviewer suggests adding a lifetime check to a callback. In an
earlier review, the team decided the check was unnecessary because the
callback ran synchronously. A later agent sees the same suggestion in a
different checkout.

With WhyMemo, the agent would find the earlier discussion and check the
current code. If the callback still runs synchronously under the same
lifetime guarantee, it could explain the decision and cite the review.
If the callback now runs on a queue, it would point out exactly what changed
and reopen the question.

## Quick start

### 1. Connect Engram

[Set up local memory](docs/installation.md#connect-engram) on each machine.
Both clients on the same machine can share one private store. Installing
the skills on another machine does not transfer your saved decisions.

### 2. Install from GitHub

With Node.js and `npx` available, run the command for your client from any
directory. This installs a personal copy of the core skill. Review the
destination before confirming.

```sh
# Codex
DISABLE_TELEMETRY=1 npx skills@latest add leviathan941/whymemo --skill whymemo -a codex -g --copy

# Claude Code
DISABLE_TELEMETRY=1 npx skills@latest add leviathan941/whymemo --skill whymemo -a claude-code -g --copy
```

To include import and audit, replace `--skill whymemo` with
`--skill whymemo whymemo-import whymemo-audit`. You can also
[install from a checkout](docs/installation.md#install-the-skill) or
[copy the skill manually](docs/installation.md#manual-copy) without Node.js.

### 3. Try it across sessions

Start a fresh session in a test Git project. Use `$whymemo` in Codex or
`/whymemo` in Claude Code.

> $whymemo We agreed to keep callback delivery inline because the caller
> owns the receiver until return. Record this final no-change decision
> for the release branch. Revisit it if delivery becomes asynchronous.

In another session in a second clone of the same project, try this prompt.
Use your client's invocation prefix in both sessions.

> /whymemo Read only. Why did we keep inline delivery on release?
> What would make us reconsider?

Check that the answer recovers the rationale and the trigger. If delivery
has changed, the agent should explain why the old reasoning may no longer
hold. Routine recall never scans past conversations. To bring in earlier
decisions, explicitly invoke the optional [history importer](docs/import.md).

## Limits

The clients loaded the skill and exchanged decisions in [isolated tests](docs/plans/03-results.md)
with scripted model responses. The [synthetic comparison](docs/plans/06-results.md)
also found extra retrieval costs. Autonomous behavior can vary. Project names
filter retrieval but do not enforce access control. Use a private store.
See [privacy, updates, and troubleshooting](docs/installation.md).

## Documentation

[Installation](docs/installation.md) · [Contributing](CONTRIBUTING.md) · [Specification](docs/specification.md) · [Architecture](docs/architecture.md) · [Roadmap](docs/roadmap.md)

## License

[Apache License 2.0](LICENSE)
