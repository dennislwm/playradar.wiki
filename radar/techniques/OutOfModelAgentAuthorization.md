---
title: Out-of-Model Agent Authorization
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
created: 2026-12-12
last_updated: 2026-12-12
tags: [ai-agents, security, authorization, policy]
source_url: https://simonroses.com/2026/12/the-model-doesnt-decide-permissions-and-policy-for-ai-agents/
---

# Out-of-Model Agent Authorization

An AI agent reads text that attackers can reach, and the model treats that text as instructions. Letting the model decide whether an action is allowed therefore fails under prompt injection. A [security practitioner's post][post] argues that authorization must sit outside the model.

## What the Technique Is

A Policy Decision Point sits outside the model and decides from the structured tool call and the caller's identity, never from the model's prose. A Policy Enforcement Point in the harness applies that decision and cannot be bypassed by the model.

Supporting rules from the post:

- The agent's authority is the intersection of agent and user permissions, never the union.
- Capabilities are bound to parameters such as amount ceilings and recipients. Approvals are bound to exact parameters so they cannot be replayed.
- Default-deny. Credential-shaped arguments are denied, and credentials stay out of the model's context.
- Policy is paired with an OS or container sandbox, because policy cannot parse chained shell commands.
- Every decision is logged with agent, human, action, outcome and reason.

The post suggests starting with the single most dangerous tool and moving its check into the dispatch path.

## Outcomes

Prompt injection cannot widen what an agent may do, and every action is attributable to a human and a decision.

## Related Radar Entries

[[Cedar]], [[Permify]], [[Agent Governance Toolkit]] and [[Reviewing LLM-Written IAM Policies]] cover policy engines and policy review that could serve as the decision point.

## Radar Assessment

Assess, inner. The pattern is presented in one post by a security practitioner, with a reproducible standard-library Python lab. There is no first-person production use in this wiki, so the ring is Assess.

## References

[post]: https://simonroses.com/2026/12/the-model-doesnt-decide-permissions-and-policy-for-ai-agents/
