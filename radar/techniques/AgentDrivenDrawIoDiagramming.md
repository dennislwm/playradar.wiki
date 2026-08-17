---
title: Agent-Driven Draw.io Diagramming
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# Agent-Driven Draw.io Diagramming

Asking an AI agent to produce a diagram usually means it either can't do it well, or it produces a static image disconnected from any editable source. This technique instead wires the agent up to Draw.io through the Model Context Protocol (MCP), so the agent edits native, editable `.drawio` XML files directly rather than generating a picture.

The [Draw.io Agent Skill][1] pattern connects to the official Draw.io MCP server (`@drawio/mcp`, run over stdio) and layers a set of working methods on top: choosing the right diagram format, using proper containers, routing connectors cleanly, and keeping labels concise. Documented use cases span cloud architecture and network topology diagrams, CI/CD pipelines with approval gates and rollback paths, Kubernetes namespace hierarchies, event-driven architectures, OAuth/OIDC flows, C4, UML, and entity-relationship diagrams, multi-page `.drawio` file editing, and converting Mermaid diagrams into Draw.io format. Provider-specific guidance layers extend the same core rules to Azure, AWS, and GCP iconography.

A second, independent implementation of the same pattern exists for [GitHub Copilot][2], confirming this is a cross-platform technique rather than a single vendor's trick. One documented limitation: the hosted MCP App Server currently accepts native Draw.io XML only, not Mermaid or CSV input directly.

## Radar Assessment

Placed in **Techniques / Assess / center**.

Two independent implementations across different agent platforms (a general Claude-oriented skill and a GitHub Copilot skill with active, recent commits) indicate this is a reproducible pattern rather than a one-off experiment. Center position reflects that the mechanics are well documented and concrete, contingent mainly on the user configuring an MCP-connected agent to try it. There is no first-person use yet, so it remains Assess rather than Trial.

Trial gate: use an MCP-connected agent to generate or edit a real `.drawio` diagram in the user's own workflow.

## References

[1]: https://thomasthornton.cloud/drawio-agent-skill/
[2]: https://github.com/thomast1906/github-copilot-agent-skills/tree/main/.github/skills/drawio-mcp-diagramming
