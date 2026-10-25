---
title: Hindsight
type: platform
created: 2026-10-25
last_updated: 2026-10-25
related: ["[[okf-agent-memory]]", "[[MCP Memory Service]]", "[[Playradar]]"]
sources: ["https://github.com/vectorize-io/hindsight"]
radar_quadrant: Platforms
radar_ring: Assess
radar_position: inner
---

# Hindsight

Hindsight is an [MIT-licensed agent memory system][repo] built so that AI agents learn over time instead of starting each session from nothing.

## The Problem It Addresses

An AI assistant normally forgets everything between sessions. A team that wants an agent to remember a customer's preferences, a codebase's quirks or a past mistake has to build its own storage, retrieval and summarisation. Hindsight supplies that layer as a service the agent can call.

## How It Works

Memories are organised into banks, and the agent works with three operations: retain (store), recall (retrieve) and reflect (draw conclusions from what is stored). The server runs through Docker, pip or Helm, and clients exist for Python, Node.js, Go, the command line and REST. It stores data in PostgreSQL with pgvector (or Oracle AI Database) and supports more than 25 language model providers, including local models. A wrapper adds memory to existing OpenAI or Anthropic clients with minimal code changes.

## Integrations

The project lists more than 60 integrations. These include coding agents such as Claude Code and Cursor, agent frameworks such as LangGraph and CrewAI, and no-code tools such as n8n and Zapier. A built-in MCP server lets any MCP-capable agent use it directly.

## Evidence and Caveats

The project claims state-of-the-art results on the LongMemEval benchmark and says independent researchers at Virginia Tech and The Washington Post reproduced them. Scores for other vendors are self-reported, so comparisons should be treated with care.

## Radar Assessment

Hindsight sits in the **Assess** ring of the **Platforms** quadrant, at inner position. The repository shows about 53,500 stars, 144 open issues, published PyPI and npm packages, a Helm chart and a managed cloud option, and it was created on 2025-10-30. That is strong external maturity, but no first-person production use exists, so the ring is Assess. Inner position reflects a clear trial path through a single Docker deployment and its overlap with existing memory blips such as the okf-agent-memory tool.

## References

[repo]: https://github.com/vectorize-io/hindsight
