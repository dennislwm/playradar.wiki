---
title: Agent Harness Anatomy
radar_quadrant: Techniques
radar_ring: Assess
radar_position: outer
---

# Agent Harness Anatomy

A language model only takes text in and gives text out, and remembers nothing between calls. The harness is the software around it that turns it into an agent. Knowing its parts helps a team compare agent products and decide what to build.

## The Parts

The common parts are prompt assembly, tool execution, sessions, memory and guardrails, run in a loop where the model reasons, acts and reads the result. A [visual guide by Maarten Grootendorst][guide] compares how pi, OpenCode, Hermes and OpenClaw handle these, including shortening long conversations and editing files precisely.

## Limits

The comparison is a snapshot of particular code versions and rates no harness for maturity.

## Related

[[HarnessEngineering]] and [[HarnessHandbook]] cover improving and documenting harnesses.

## Radar Assessment

Placed in Assess within Techniques, at the outer edge. It is a useful shared vocabulary, but overlaps existing harness entries and has no confirmed first-person use.

## References

[guide]: https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses
