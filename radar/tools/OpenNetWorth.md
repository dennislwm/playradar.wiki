---
title: open-net-worth
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# open-net-worth

A finance assistant that only summarises numbers is limited, and one that can act on the books needs guardrails. open-net-worth is a self-hosted personal finance app with an AI agent that works on a local ledger, budgets and investments, so the data stays on the user's own machine.

## What It Does

The [repository README][repo] describes an agent named Lucius that works through a registry of tools. It manages budgets and investments and can place trades through connected brokers. The README is promotional and its claims are unverified here.

## Permission Model

Each tool has a permission level: `always_allow`, `needs_approval` (the default) or `blocked`. The level is enforced when the tool is dispatched. A confirm card shows a change before it is written.

## Constraints

The README states that Windows installers are not code-signed yet. The release list could not be read, so no current version is confirmed. The license is AGPL-3.0.

## Project Status

The repository was created on 2026-10-15 and had 478 stars and 39 open issues when checked, according to the [GitHub API][api]. The README reports 1,031 commits.

## Related Radar Entries

- [[Sure]]: another self-hosted personal finance app.
- [[Plannotator]]: a human approval step in front of agent changes.

## Radar Assessment

open-net-worth is placed in Assess at inner position. The per-tool permission model is a useful pattern for agents that act on money. The project is one month old and its claims come from its own README. There is no first-person use, so the ring is Assess.

## References

[repo]: https://github.com/open-net-worth-ai/open-net-worth
[api]: https://api.github.com/repos/open-net-worth-ai/open-net-worth
