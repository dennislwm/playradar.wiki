---
title: Folder-as-Agent-Architecture Workspace
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Folder-as-Agent-Architecture Workspace

AI coding agents work better when their context is organised, but most project folders grew by accident. This technique designs the folder structure itself as the agent's architecture, so the layout tells the agent what to read, in what order, and where results go.

## The Pattern

A process, idea or problem is mapped to one of several workspace forms: pipeline, record library, knowledge bundle, context map or system map. There are two modes: build a new workspace, or restructure an existing folder, repo or vault. A "walk test" checks that an agent can follow the resulting structure.

## Reference Implementation

icm-architect is an [Agent Skills folder][readme] under the MIT licence. The author says it installs into Claude Code, Codex, Gemini CLI and Cursor; this was not verified. Optional standard-library Python scripts check links and draw graphs. The README cites an [arXiv paper][paper] for the underlying idea.

## Limits

The repository has 13 commits, no tagged releases and no visible adopters. Distribution is by copying a folder rather than installing a package.

## Maturity Signals

The repository was [created on 2026-07-18][api]. At review it had 10,368 stars and 31 open issues and pull requests.

## Related

[[Johnny.Decimal]], [[Home Repo Pattern]] and [[Personal Wiki Skill]] also treat file organisation as a deliberate design choice.

## Radar Assessment

Folder-as-Agent-Architecture Workspace is placed in Assess within Techniques, at the inner position. Using folder structure as agent context is a reusable approach independent of any one tool. The star count shows interest, but no first-person use is confirmed.

## References

[readme]: https://github.com/RinDig/icm-architect
[paper]: https://arxiv.org/abs/2603.16021
[api]: https://api.github.com/repos/RinDig/icm-architect
