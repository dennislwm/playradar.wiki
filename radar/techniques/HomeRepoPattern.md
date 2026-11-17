---
title: Home Repo Pattern
type: technique
created: 2026-11-17
last_updated: 2026-11-17
related: ["[[AGENTS.md Inversion]]", "[[Parallel Coding Agents with tmux]]"]
sources: ["https://www.aihero.dev/the-home-repo-pattern"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# Home Repo Pattern

A coding agent started inside one repository sees only that repository. When a project spans several, each repo gets its own copy of skills and agent setup, and planning across them lacks the whole picture. The [Home Repo Pattern][post] keeps one repository that holds the skills, the AGENTS.md steering file and shared documents, and runs agents from there.

Its AGENTS.md lists the other repositories, each with a name, a local path and a clone address, so the agent can open or clone them as needed. Code and history stay in each repository, and each feature gets its own worktree. The post reports that about 20 repositories work well and suggests grouping pointers by area beyond that.

## Radar Assessment

The pattern is placed in **Assess** at the center position. It comes from a single blog post updated on 2026-11-12, with no independent evidence of results. There is no first-person use, so the ring is Assess.

## References

[post]: https://www.aihero.dev/the-home-repo-pattern "The Home Repo Pattern, AI Hero"

- [post]
