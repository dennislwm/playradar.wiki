---
title: backlog-ranker
type: tool
created: 2026-10-25
last_updated: 2026-10-25
related: ["[[Deterministic-Tool / Agent-Reasoning Partition]]", "[[jev-review]]", "[[Playradar]]"]
sources: ["https://github.com/Spantree/backlog-ranker"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# backlog-ranker

backlog-ranker is a [command-line tool][repo] that ranks a GitHub repository's open issues, or a Linear team's pending issues, using a rubric the user writes in YAML.

## The Problem It Addresses

A long backlog forces someone to decide what to work on next, and that ranking usually rests on gut feel that is hard to explain or repeat. A written rubric makes the ranking consistent and open to challenge.

## How It Works

A decision model (TypeSafe's Jev) answers narrow per-issue questions, such as how large the impact is or whether an issue is a security concern. Ordinary code handles weighting, ROI, pinning, holding, caching and tie-breaking, so the model never produces the final order itself. The tool is read-only and sends issue text only for allowlisted sources. A `calibrate` command compares the rubric's order with the user's own hand ranking, which shows whether the rubric matches real priorities.

## Stack and Limits

It is written in TypeScript, runs on Node 22 or later or Bun, and is released under the MIT license. The repository has 198 commits, CI workflows, a changelog, a roadmap and docs, but 0 stars, 0 forks and no releases, and it was created on 2026-10-15.

## Radar Assessment

backlog-ranker sits in the **Assess** ring of the **Tools** quadrant, at inner position. The idea of keeping the model to narrow questions and leaving arithmetic to code follows the existing Deterministic-Tool / Agent-Reasoning Partition blip. The ring rests on that idea and not on maturity, because the project is days old and has no releases. No first-person production use exists.

## References

[repo]: https://github.com/Spantree/backlog-ranker
