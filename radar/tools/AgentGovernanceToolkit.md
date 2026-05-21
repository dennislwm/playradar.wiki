---
title: Agent Governance Toolkit
type: tool
created: 2026-05-19
last_updated: 2026-05-19
related: ["[[Playradar]]", "[[radar/tools/Statewright]]"]
sources: ["https://github.com/microsoft/agent-governance-toolkit"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# Agent Governance Toolkit

A Microsoft open-source framework for runtime governance of AI agents. Sits between an agent framework and the actions the agent takes. Every tool call, resource access, and inter-agent message is evaluated against a policy document before execution. Deterministic enforcement at the application layer rather than probabilistic prompt-based safety.

## Core Design

Policy documents declare rules (field conditions, operators, actions) and defaults. The `PolicyEvaluator` evaluates each agent action at runtime — allow or deny — with sub-0.1ms overhead. Audit logs record every decision.

```
Agent Action ──► Policy Check ──► Allow / Deny ──► Audit Log    (< 0.1 ms)
```

Benchmark: prompt-based safety shows a 26.67% policy violation rate in red-team testing. AGT's deterministic enforcement: 0.00%.

## OWASP Agentic Top 10

Covers all 10 OWASP Agentic risks including prompt injection, excessive agency, tool poisoning, and privilege escalation. Verified via `agt verify` CLI command; CI integration via `agt verify --evidence --strict`.

## Integrations

Works with AWS Bedrock, Google ADK, Azure AI, LangChain, CrewAI, AutoGen, OpenAI Agents, and 20+ other frameworks. SDKs available for Python, TypeScript, .NET, Rust, and Go. Model Context Protocol (MCP) extension available.

## Comparison to Statewright

Statewright (Assess/inner) controls which tools an agent can access at each workflow phase via JSON state machines — workflow-level constraint. AGT operates at the action-evaluation layer with explicit policy rules and audit logging — security-level enforcement. The two are complementary at different abstraction levels.

## Maturity

1,576 GitHub stars; MIT licensed; v3.5.0 (public preview as of 2026-05-19); 13,000+ tests; Python package on PyPI, TypeScript on npm, .NET on NuGet.

## Radar Assessment

The Agent Governance Toolkit sits in the **Assess** ring of the **Tools** quadrant, at center position. First studied via the GitHub repository on 2026-05-19; no personal use. Addresses a real and growing problem — deterministic enforcement of AI agent behaviour — with a well-tested, multi-language implementation. Center position reflects public preview status, enterprise orientation, and limited applicability to personal or solo projects without production AI agent deployments. The remaining gate before moving inner is a personal agent project that requires runtime policy enforcement rather than workflow-level tool restriction.
