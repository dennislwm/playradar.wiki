---
title: SREGym Typed-Judgment Diagnosis
type: technique
created: 2026-10-08
last_updated: 2026-10-08
related: ["[[Deterministic-Tool / Agent-Reasoning Partition]]", "[[Propose-Then-Validate Agent Gate]]", "[[Deterministic Coordination over Agent Adjudication]]", "[[strands-decider]]", "[[jev-review]]"]
sources: ["https://github.com/SREGym/SREGym/tree/1a668ee5aab5c5622ae748fe92c51d9f80458021/clients/jev_diag"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# SREGym Typed-Judgment Diagnosis

Diagnosis agents that let a language model explore a failing system freely tend to wander, spend many tokens and leave no clear record of why they reached a conclusion. The [jev_diag client in SREGym][src] shows a tighter pattern: code collects the evidence, a typed-judgment model answers a few narrow questions, and code writes the conclusion.

## The Pattern

The client's own description is a diagnosis-only site reliability agent with deterministic cluster state collection and Jev classification. Code gathers Kubernetes state using kubectl, pod logs and alerts. It then asks Jev, TypeSafe's judgment model, bounded questions, for example which component is the origin of the fault, what kind of object carries the change, and whether any fault is visible at all. A follow-up question about fault category and the best evidence is asked only for the chosen component, because it needs the first answer. The diagnosis text is assembled in code from the typed answers.

## Supporting Practices

The client records every step in a decision trace, and records raw kubectl output so collection can be replayed offline. It trims the evidence to fit a token budget before each request. A default tree mode investigates candidate components iteratively, and a one-shot mode uses two fixed requests.

## Limits

The example lives inside a benchmark repository with no README, so the pattern must be read from the code. The surrounding repository is MIT licensed with about 331 stars. There is no first-person use.

## Radar Assessment

This pattern is placed in **Assess** at the inner position. It is a concrete worked example of keeping workflow control in code and using a model only for bounded judgments, which relates to the existing deterministic-partition blips. It is the Jev-based counterpart to those, with an audit trail built in.

## References

[src]: https://github.com/SREGym/SREGym/tree/1a668ee5aab5c5622ae748fe92c51d9f80458021/clients/jev_diag "SREGym jev_diag client at the reviewed commit"

- [src]
