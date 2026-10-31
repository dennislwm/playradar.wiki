---
title: Eval-Gated Subagent Consolidation
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Eval-Gated Subagent Consolidation

Many agent systems are built as a router in front of specialist sub-agents, such as billing, shipping and returns. The design looks tidy but can become costly and hard to maintain: some sub-agents do not earn their separate context, and some always run together. Choosing between one agent and many is often a matter of opinion. Eval-Gated Subagent Consolidation replaces the opinion with a score taken before and after every change ([kit][kit]).

## The practice

- Measure: find or build evals and score the current system.
- Combine: merge sub-agents that always run together.
- Fold: turn each remaining sub-agent into a skill plus tools inside one main agent, one at a time, comparing scores after each step.
- Keep any sub-agent that earns its own context, and call it as a tool that returns structured results.
- Upkeep: one small team owns the system prompt and the shared eval, and each domain team owns its skills.

A sub-agent is removed only when its replacement holds up on the numbers.

## Reference implementation

The [single-agent-loop-kit][kit] from Anthropic is a skill plus a small reference loop and a runnable support-desk example with a router and six sub-agents. It is licensed under Apache-2.0. It audits the system, gives each sub-agent a verdict (fold, merge, call as a tool, or keep), and pauses before any paid run with a token estimate.

## Constraints

- The kit is a reference implementation. It is not maintained and does not accept contributions.
- Only two runs of the example were done on a real model, by one person on one model. The merge and upkeep steps have not been run on a real model.
- The approach does not fit systems with no sub-agents, systems whose sub-agents justify their context (parallel research or independent verification), or systems that cannot be scored.

## Radar Assessment

Eval-Gated Subagent Consolidation sits in Techniques, Assess, inner. It extends evaluation practice from judging answers to judging architecture, which complements [[LLM Evaluation Methodology]] and [[Agentic Test Pyramid]]. It stays in Assess because the evidence is a vendor reference kit with two real-model runs and no first-person production use.

## References

[kit]: https://github.com/anthropics/single-agent-loop-kit
