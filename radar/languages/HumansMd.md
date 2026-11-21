---
title: HUMANS.md
radar_quadrant: Languages
radar_ring: Assess
radar_position: outer
created: 2026-11-21
last_updated: 2026-11-21
related: []
---

# HUMANS.md

AI agents read project files that describe a codebase, but nothing describes the person they work for. Each agent has to guess how that person likes to receive answers, when to ask before acting and when an interruption is welcome. HUMANS.md proposes a standard file for those preferences.

## What It Is

[HUMANS.md][repo] is an open file format meant to sit beside AGENTS.md. The repository summarises the split as AGENTS.md for the codebase and HUMANS.md for the person. The file tells an agent how to write to its user, when to ask for decisions and when to interrupt. A [project site][site] hosts the specification, and the repository names a Claude Code plugin.

## Maturity Signals

The specification is at version 0.3 and is a draft. The repository was created on 2026-10-15 and has 47 stars, two forks, one open issue and no releases. The specification is licensed CC-BY-4.0 and the reference tools Apache-2.0. The page says agent support must be checked per version and per tool.

## Radar Assessment

HUMANS.md sits at Languages, Assess, outer. The idea addresses a real gap, but the format is three weeks old, still a draft and has no release. The quadrant fit is loose, since the file works as a convention closer to a technique. The user has not used it, so the ring stays at Assess. Trial would need a HUMANS.md file that an agent in the user's own workflow demonstrably follows.

## References

[repo]: https://github.com/cmdai-hq/HUMANS.md
[site]: https://humansmd.dev
