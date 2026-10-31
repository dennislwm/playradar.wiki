---
title: Internal Agents Map
type: reference
---

# Internal Agents Map

Companies that build AI agents for their own teams publish them under many different names, which makes their designs and operating boundaries hard to compare. [Internal Agents Map][repo] is a public catalog and learning exchange that groups them under one definition: "Internal agents are AI systems organizations build or adapt to do work for their own teams."

## What it contains

- A catalog of 53 agents across 42 organizations, plus 15 infrastructure records covering platforms and supporting patterns. Entries span work areas such as coding, code review, security, finance operations and support.
- Evidence: 125 sources and 1,183 claims, each linked to public sources. Company-reported metrics are kept separate from the map's own judgments, and missing details are marked "unknown" rather than assumed absent.
- Classifications of agent autonomy (drafts-reviewed, human-in-the-loop or autonomous) and supervision level, adapted from Dan Shapiro's framework and applied to specific workflows rather than whole companies.
- Supporting documents: architecture patterns, adoption observations, inclusion rules and a data schema.

## How it is used

Readers browse the catalog at [internal-agents.com][site] or in the repository docs, download the structured data in `data/agents.json`, or contribute missing approaches and better evidence through the record template and contribution guide.

## Constraints

- The code is MIT-licensed and the content and data are CC BY-SA 4.0. The GitHub license field reads NOASSERTION.
- GitHub shows 6 stars, 2 open issues and a creation date of 2026-08-12 ([GitHub API][api]).
- The map's own judgments are not independently verified.

## Related

[[Per-Agent Execution Role Isolation]], [[Agent Governance Toolkit]] and [[Building Effective Agents (Anthropic)]] cover design and governance of agents from other angles.

## References

[repo]: https://github.com/steel-experiments/internal-agents-map
[site]: https://internal-agents.com
[api]: https://api.github.com/repos/steel-experiments/internal-agents-map
