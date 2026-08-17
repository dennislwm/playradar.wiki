---
title: Custom MCP Server Registration in Chat Clients
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# Custom MCP Server Registration in Chat Clients

The Model Context Protocol (MCP) lets chat applications like Claude and ChatGPT call out to external tools and data sources. Getting a custom, self-hosted MCP server actually recognized inside each client, though, is not a uniform process, and the steps differ sharply enough between platforms that the registration process itself is a technique worth documenting, independent of what the server does.

In [Claude][1], registering a custom MCP server is a short, direct flow: open the connectors menu next to the chat prompt, choose to add a custom connector, and supply the server's URL plus any authentication details. The connector can then be toggled on or off per conversation.

In ChatGPT, the same task requires several more steps: enabling "Developer mode" in security settings, opening the plugins directory, filling in a "New Plugin" form with the server URL, and accepting a risk warning before the connector becomes available. Even once registered, the MCP has to be manually selected by name from a menu before each use, and it is unavailable at all inside ChatGPT's Advanced Voice mode. Both platforms warn users that unverified custom connectors can expose them to data-theft risk.

## Radar Assessment

Placed in **Techniques / Assess / center**.

This is a concrete, actionable technique tied to specific, currently-accurate steps on two major chat platforms, which argues for a central position rather than a peripheral one. It has not yet been exercised in the user's own workflow, so it remains Assess rather than Trial. Center reflects that the mechanics are precise and gated mainly by hands-on trial, not by uncertainty in the technique itself.

Trial gate: register and use a custom MCP server on at least one of these platforms in the user's own workflow.

## References

[1]: https://til.simonwillison.net/llms/mcp-in-claude-and-chatgpt
