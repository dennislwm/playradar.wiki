---
title: TokenEconomizer
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# TokenEconomizer

Coding agents repeat the same waste. They rediscover facts about a repository, such as which build step must run first. They send definitions for tools they never use. They retry failing actions. [TokenEconomizer][te] is an open-source plugin from Microsoft Research and collaborators that cuts this cost without changing the agent's model or code. It supports Claude Code, Codex, GitHub Copilot CLI and Pi, with opencode support marked experimental.

## Three mechanisms

Each can be turned on or off.

- Micro-skills: facts learned from repeated failures and from a model that reviews recent sessions. A fact is injected into later sessions once three sessions confirm it, and dropped if later sessions contradict it. This is off by default.
- Tool pruning: tools unused across many prompts and sessions are removed through the agent's own settings, and one command restores them.
- Failure-loop intervention: when a turn keeps hitting the same errors, a judge model checks whether it is stuck and sends the agent a short redirect, at most once per turn by default. The plugin never stops a turn itself.

## Reported results

The authors report 18.4% to 30.9% lower mean cost on SWE-Bench across five agent and model combinations. Cost was lower in all 30 repository-by-combination cells, and Pass@1 rose in four of five combinations. Savings also held on Web-Bench and two security-auditing benchmarks. These are the authors' figures.

## Constraints

- Learned data is stored locally in `~/.tokeneconomizer`, and the plugin's own model calls run through the user's existing agent login, with their cost included in its reports.
- Apache-2.0 license. GitHub shows 2290 stars, 6 open issues and a creation date of 2026-10-13 ([repository][api]).

## Radar Assessment

TokenEconomizer sits in Tools, Assess, inner, alongside [[Codeburn]] and [[Claude Context Optimizer]]. It is the only entry here with benchmark results across several agents. It stays in Assess because the results come from its authors and there is no first-person production use.

## References

[te]: https://github.com/microsoft/TokenEconomizer
[api]: https://api.github.com/repos/microsoft/TokenEconomizer
