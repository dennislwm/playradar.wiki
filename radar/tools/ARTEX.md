---
title: ARTEX
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# ARTEX

Security testing is slow and findings can be hard to verify. ARTEX uses AI agents to carry out authorized penetration tests and ties each finding to the traffic that proves it.

## What It Does

[ARTEX][repo] plans a goal into steps, runs real security tools in isolated containers, records traffic, and applies approval gates, scope rules and budgets. It is self-hosted and works with different AI models.

## Limits

It needs Docker and a PostgreSQL database, and some controls are off by default. It must only be pointed at systems you are authorized to test.

## Maturity Signals

AGPL-3.0, a community continuation of an earlier project, [created on 2026-10-08][api], with about 45,000 stars and 220 open issues and pull requests at review.

## Radar Assessment

Placed in Assess within Tools. Interest is very high, but the age of the project, the open backlog and the risk of an autonomous attack tool call for care. No confirmed first-person use.

## References

[repo]: https://github.com/BaaRai/ARTEX
[api]: https://api.github.com/repos/BaaRai/ARTEX
