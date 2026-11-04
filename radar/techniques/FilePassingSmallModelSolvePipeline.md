---
title: File-Passing Small-Model Solve Pipeline
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# File-Passing Small-Model Solve Pipeline

One long agent conversation tends to drift, and frontier models are costly to run on every step. This pipeline splits one programming problem across several small models. Each starts with a fresh context and hands work to the next only through files on disk.

## The pattern

The [team-solve workflow in memdoor][example] uses five small models. A planner writes a plan. Two ideators propose algorithms in parallel. A solver writes the solution. A test step runs the public samples, a reviewer turns the output into repair instructions, and a repair worker fixes the program if needed. A final check compares the output with the samples using `diff`. A script, not a model, decides whether the run passes.

## Evidence

On the first ten LiveCodeBench Hard problems, the workflow averaged 9.8 out of 10 against 9.6 for the authors' own harness. The example itself notes that the sample is small and that contamination is not ruled out. The [memdoor README][readme] reports 9.8 for five Qwen3.8-27B agents against 8.0 for a frontier model in a single call. Both figures are the project's own measurements.

## Relation to existing blips

The script-decides-pass step overlaps with Deterministic Coordination over Agent Adjudication. This pattern is distinct in its use of fresh-context small-model roles and file-only handoff. The two are linked, not merged.

## Radar Assessment

The technique sits in Assess, center position. The structure is reusable beyond memdoor, but the evidence is a self-reported benchmark on ten problems. There is no first-person production use yet.

## References

[example]: https://github.com/guregodevo/memdoor/tree/main/examples/workflows/team-solve
[readme]: https://github.com/guregodevo/memdoor/blob/main/README.md
