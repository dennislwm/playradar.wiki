---
title: Reviewing LLM-Written IAM Policies
type: technique
created: 2026-11-17
last_updated: 2026-11-17
related: ["[[Automated Least-Privilege Remediation]]", "[[AWS Best Practices Skill]]", "[[Per-Agent Execution Role Isolation]]"]
sources: ["https://engseclabs.com/blog/things-llms-get-wrong-about-aws-iam/"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# Reviewing LLM-Written IAM Policies

Coding agents write AWS access policies quickly, and some of what they write is wrong in ways that look reasonable. A [post by Alex Smolen on EngSecLabs][post] lists three habits to correct on review. Agents add Deny statements to ordinary identity policies, where the author advises caution and says Deny suits organization-wide limits. Agents use permissions boundaries as a general restriction, when they are meant to constrain administrators who create roles. Agents also add an Allow for `sts:GetCallerIdentity`, which needs no permission and cannot be blocked.

The post proposes no tool. The reusable step is a short review checklist applied to any agent-written policy before it is deployed.

## Radar Assessment

The technique is placed in **Assess** at the center position. It rests on one author's blog post dated 2026-11-05 and gives no evidence beyond the author's judgment. There is no first-person use, so the ring is Assess.

## References

[post]: https://engseclabs.com/blog/things-llms-get-wrong-about-aws-iam/ "Things LLMs get wrong about AWS IAM, EngSecLabs"

- [post]
