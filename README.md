# WhyMemo

Engineering memory for AI coding agents. Preserve decisions, rejected
alternatives, and the reasoning behind them across sessions and checkouts.

**Pre-alpha.** The WhyMemo skills work with local
[Engram](https://github.com/Gentleman-Programming/engram) memory. The pilot
covers Codex CLI and Claude Code on Linux. No release has shipped.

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

1. [Connect Engram](docs/installation.md#connect-engram) to your client.
   Both clients can share one private store. No cloud account or hooks are
   required for Engram.
2. From a local WhyMemo checkout containing `skills/whymemo/SKILL.md`, run
   **one** command for your client. These install a personal copy. Check
   for an existing copy first. A [manual install](docs/installation.md#manual-copy)
   works without Node.js.

```sh
# Codex
DISABLE_TELEMETRY=1 npx skills@latest add "$PWD" --skill whymemo -a codex -g --copy

# Claude Code
DISABLE_TELEMETRY=1 npx skills@latest add "$PWD" --skill whymemo -a claude-code -g --copy
```

3. Start a fresh session in your target Git project. Use `$whymemo` in
   Codex or `/whymemo` in Claude Code. Try the following in a test project.

> $whymemo We agreed to keep callback delivery inline because the caller
> owns the receiver until return. Record this final no-change decision
> for the release branch. Revisit it if delivery becomes asynchronous.

In another session in a second clone of the same project, try this prompt.
Use your client's invocation prefix in both sessions.

> /whymemo Read only. Why did we keep inline delivery on release?
> What would make us reconsider?

Check that the answer recovers the rationale and the trigger. If delivery
has changed, the agent should explain why the old reasoning may no longer
hold. Routine recall never scans past conversations. The optional
[history importer](docs/import.md) installs separately.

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
