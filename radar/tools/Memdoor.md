---
title: memdoor
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# memdoor

Teams that want a coding agent often must pick a hosted model and create an account. They also find that long agent runs fail midway with no way to resume. memdoor is a coding agent and workflow runner that works with a local model or a provider key, without an account.

## What it does

The [memdoor README][readme] describes an agent that reads files, edits code and runs checks. A decision model trims unnecessary input tokens and ends turns that stop making progress. Workflows are YAML graphs in which independent steps run in parallel. A step counts as done only when its check passes. Approval gates pause a run for human review, and a failed run resumes at the failed step. The project also offers editor integration, command-line scripting and GitHub Actions.

## Evidence and caveats

The project claims that five Qwen3.8-27B agents running a memdoor workflow averaged 9.8 of 10 on the first ten LiveCodeBench Hard problems, against 8.0 for a frontier model in a single call. It also cites a 74% drop in input tokens on a codebase question with the decision model enabled. These are the project's own measurements, not independent verification. The [repository][repo] is Apache-2.0 licensed, was created on 2026-10-05, and has 360 stars and 13 open issues.

## Radar Assessment

memdoor sits in Assess, center position. It is young and self-benchmarked, and the check-gated, resumable workflow design is the part worth exploring. The reusable pattern behind its benchmark is recorded separately as File-Passing Small-Model Solve Pipeline. There is no first-person production use yet.

## References

[readme]: https://github.com/guregodevo/memdoor/blob/main/README.md
[repo]: https://github.com/guregodevo/memdoor
