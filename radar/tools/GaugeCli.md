---
title: Gauge CLI
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# Gauge CLI

A product can look fine to its builders while coding agents get stuck on it: an interactive command blocks the agent, deprecated APIs get used, or a Skill that should have helped is ignored. Gauge CLI measures this by running real agents against the product and showing where they fail.

## How it works

The [Gauge CLI README][gauge] describes an open-source command-line tool for improving "Agent Experience" of Skills, CLIs, SDKs, MCPs and docs. It runs real agents (Claude Code, Codex, Pi and OpenCode) in fresh Docker sessions against the working-tree version of the material under test. Transcripts are normalized, the user's coding agent analyzes the evidence and saves findings, and `gauge run compare` contrasts batches before and after a fix.

## Requirements

It needs Node.js 22.13 or later and Docker. The README describes a free local mode and a paid hosted tier.

## Maturity

The [GitHub repository][gauge-api] shows an MIT license, about 107 stars and 1 open issue. It was created on 2026-10-20, so it is very new.

## Radar Assessment

Gauge CLI sits in Assess, outer position. The before-and-after testing loop addresses a real gap for anyone publishing tools that agents consume. The repository is two weeks old and there is no first-person use, so it is worth watching rather than trialling.

## References

[gauge]: https://github.com/gauge-sh/gauge-cli
[gauge-api]: https://api.github.com/repos/gauge-sh/gauge-cli
