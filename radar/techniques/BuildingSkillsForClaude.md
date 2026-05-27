---
title: Building Skills for Claude
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Building Skills for Claude

Building Skills for Claude is Anthropic's documented methodology for creating reusable Claude Code skills — slash-command behaviours packaged as SKILL.md files that can be installed into any project. The official guide covers skill file structure, instruction writing conventions, argument handling, and patterns for common skill types including research, build, and review workflows.

## Radar Assessment

Claude Code skills are a first-class extension mechanism that allow teams to encapsulate domain-specific workflows as reusable slash commands. Without a documented methodology, skill authors reinvent conventions independently, producing inconsistent results. Anthropic's official guide establishes canonical patterns: how to structure the SKILL.md frontmatter, how to write instructions the model follows reliably, and how to handle optional versus required arguments.

Placed in Assess at inner position because Claude Code adoption is growing and the skill ecosystem is becoming a meaningful part of how teams customise their AI coding environment. The inner position reflects that developers and teams writing their own skills should be consulting the official guide rather than inferring conventions from examples. The guide is distinct from the Anthropic Skills Repository (a library of pre-built skills) — it is the methodology for authoring skills, not a collection of them.

The guide is the authoritative reference for skill quality; skills written without it tend to have unreliable argument handling and unclear instruction boundaries.
