---
title: GCPU
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# GCPU

AI agents lose time passing every action between the graphics processor that thinks and the main processor that acts.

## What It Does

[GCPU][repo] runs the model, the agent's files, shell and tools inside the graphics processor. The project reports faster first responses than vLLM, a common model server, on NVIDIA A100 hardware.

## Limits

It needs Linux and an NVIDIA GPU, was measured mainly on A100 cards, and the speed figures are the project's own. Its documentation notes unresolved differences between some published numbers.

## Maturity Signals

Apache-2.0, [created on 2026-12-09][api], about 340 stars at review.

## Radar Assessment

Placed in Assess, outer position, within Tools. A novel design that is very young and unverified. No confirmed first-person use.

## References

[repo]: https://github.com/Generated-Computers/GCPU
[api]: https://api.github.com/repos/Generated-Computers/GCPU
