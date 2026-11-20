---
title: Agent Runtime Ingress Patterns
type: technique
created: 2026-11-20
last_updated: 2026-11-20
related: ["[[AWS Bedrock AgentCore]]", "[[JWT Authorizers for API Gateway]]"]
sources: ["https://aws.amazon.com/blogs/security/securely-exposing-amazon-bedrock-agentcore-runtime/"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# Agent Runtime Ingress Patterns

An AI agent that runs for hours on behalf of a user raises a security problem. The user's login expires mid-task, and a long-lived stored credential gives the agent broad standing access. [An AWS Security Blog post][blog] describes how to place a controlled entry layer in front of an agent runtime so that the agent always acts within the invoking user's permissions.

The post lists eight requirements for that layer: authentication, authorization, least privilege at each hop, identity propagation, edge security, a restricted network path, content protection and audit logging. Each hop exchanges the inbound token for a short-lived credential valid only for the next call. For unattended work, the entry layer turns the user token into an encrypted, short-lived session key so the runtime can assert the user's identity after the user goes offline.

Two architectures implement this. Pattern A puts Amazon API Gateway in front, with a Lambda authorizer, a proxy function and a private network endpoint, and forwards the user token unchanged. Pattern B uses AgentCore Gateway with a request interceptor and Cedar policies, and swaps the user token for a machine token that the runtime accepts only from that gateway. Pattern A suits teams already standardized on API Gateway with short sessions. Pattern B suits new builds and long-running workloads, and keeps a public endpoint active. The client-supplied session ID is treated as untrusted and combined with the user identifier. The post provides deployable CDK samples and says they are starting points, not production-ready.

## Radar Assessment

Agent Runtime Ingress Patterns is placed in **Assess** at the center position. It is a reusable approach, written by the platform vendor, for a problem that grows as agents run unattended. The evidence is one vendor post with vendor samples and no first-person use, so the ring is Assess.

## References

[blog]: https://aws.amazon.com/blogs/security/securely-exposing-amazon-bedrock-agentcore-runtime/ "Securely exposing Amazon Bedrock AgentCore Runtime, AWS Security Blog"

- [blog]
