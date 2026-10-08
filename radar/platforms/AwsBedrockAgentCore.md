---
title: AWS Bedrock AgentCore
type: platform
created: 2026-10-08
last_updated: 2026-10-08
related: ["[[Model Context Protocol (MCP)]]", "[[A2A Protocol]]", "[[litellm]]"]
sources: ["https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html"]
radar_quadrant: Platforms
radar_ring: Assess
radar_position: inner
---

# AWS Bedrock AgentCore

Moving an agent from a laptop to production needs isolation between sessions, memory, identity, tool access and monitoring, and each is a project of its own. [Amazon Bedrock AgentCore][docs] is a managed platform for building, deploying and operating agents with those pieces provided as modular services.

## Services

The services can be used together or independently. Runtime is a serverless environment for deploying agents and tools with session isolation. Memory holds short-term and long-term context. Gateway turns APIs and Lambda functions into MCP-compatible tools. Identity connects to existing identity providers. Code Interpreter and Browser give agents isolated sandboxes for running code and using web pages. Observability traces agent steps in an OpenTelemetry-compatible format. Policy sets deterministic boundaries on tool calls, and Registry catalogs agents, tools and skills. Evaluations, Optimization and Payments are also listed.

## Fit

AgentCore is described as working with any open-source framework and any foundation model, and with the MCP and A2A protocols. Pricing is consumption-based with no upfront commitment.

## Radar Assessment

AWS Bedrock AgentCore is placed in **Assess** at the inner position. The evidence reviewed is AWS's own documentation, plus the owner's study notes and Terraform modules for an AgentCore sandbox. There is no first-person production use.

## References

[docs]: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html "What is Amazon Bedrock AgentCore"

- [docs]
