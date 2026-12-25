# WhyMemo

Engineering memory for AI coding agents. Preserve decisions, rejected
alternatives, and the reasoning behind them across sessions and checkouts.

**Status — planning.** This repository contains the design and work plan.
There are no installable skills or releases yet.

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

## Documentation

[Specification](docs/specification.md) · [Roadmap](docs/roadmap.md) · [Contributing](AGENTS.md)

## License

[Apache License 2.0](LICENSE)
