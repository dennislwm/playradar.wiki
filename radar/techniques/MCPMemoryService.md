---
title: MCP Memory Service
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# MCP Memory Service

MCP Memory Service is a pattern for giving AI assistants persistent memory across sessions using a locally-hosted MCP server backed by a knowledge graph. The assistant calls the server to store facts during a session and retrieves them in future sessions, building a cumulative model of user context over time. Because the server runs locally, no data leaves the machine.

## Radar Assessment

AI assistants operating on in-context memory alone lose all state at the end of each session. RAG systems address retrieval over large document corpora but are not suited for accumulating small personal facts and preferences over time. The MCP Memory Service pattern fills this gap: a lightweight local server that the assistant can write to and query, functioning as an external long-term memory store with full data sovereignty.

Placed in Assess at inner position because the pattern is technically simple to deploy (a single MCP server process), directly relevant to anyone building or using AI agents, and gaining traction as MCP adoption spreads across Claude, Cursor, and similar tools. The inner position reflects that developers working with AI agents should be actively evaluating this pattern rather than treating session memory as a fixed constraint.

The technique is distinct from RAG (document retrieval over large corpora) and from in-context scratchpad memory; it occupies a specific niche of persistent personal fact storage across sessions.
