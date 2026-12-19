---
title: agent-plane
radar_quadrant: Platforms
radar_ring: Assess
radar_position: center
---

# agent-plane

Coding agents run with access to your files and keys, and running many of them on one laptop does not scale.

## What It Does

[agent-plane][repo] is a self-hosted backend that runs each agent in small isolated virtual machines. A proxy keeps secrets unreadable to the agent. It works with different agent tools, clients and cloud providers, and sets model budgets.

## Limits

It needs an Apple Silicon Mac or Linux with virtualization support, plus about 2 GiB of memory for its control services.

## Maturity Signals

MIT, [created in November 2026][api], about 180 stars and 5 open issues and pull requests at review.

## Radar Assessment

Placed in Assess within Platforms. The secret-isolation design is attractive, but the project is about one month old. No confirmed first-person use.

## References

[repo]: https://github.com/speedshop/agent-plane
[api]: https://api.github.com/repos/speedshop/agent-plane
