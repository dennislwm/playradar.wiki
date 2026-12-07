---
title: FreeHand
type: tool
created: 2026-12-07
last_updated: 2026-12-07
related: []
sources: ["https://github.com/microsoft/FreeHand", "https://arxiv.org/abs/2612.02442"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# FreeHand

Coding-agent harnesses fix strategy, tools, timeouts and context compaction in advance. The authors of FreeHand argue that this helps weaker models but limits frontier models.

## What It Is

[FreeHand][repo] is an MIT-licensed agent harness from Microsoft. It uses a runtime prompt of about 200 words and one bash tool. The model edits its own context, and a meter shows context, cost and time. It runs in a terminal, a browser, a beta desktop app or over ACP, on macOS and Linux.

## Reported Results

The [paper][paper] abstract claims that FreeHand outscores the first-party harness of each model in all 11 settings, by 5.1 points on average at 49 percent lower cost. The authors also report that first-party harnesses win again with lower-tier models. These figures are the authors' claims and are not independently verified.

## Requirements and Limits

The README marks the project Alpha and states that FreeHand has no sandbox. Commands run with the user's permissions and nothing asks first, so untrusted code belongs in a container or virtual machine.

## Repository Signals

As of 2026-12-07 the repository has 4,282 stars and 126 open issues. It was created on 2026-11-17.

## Radar Assessment

FreeHand is placed in **Assess** at the outer position. The minimal-harness idea is worth exploring. The benchmarks come from the authors, the project is alpha without a sandbox, and there is no first-person use.

## References

[repo]: https://github.com/microsoft/FreeHand "microsoft/FreeHand repository"
[paper]: https://arxiv.org/abs/2612.02442 "Freehand: The Bitter Lesson Comes to Agent Harnesses"
