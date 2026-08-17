---
title: modelcontextprotocol/python-sdk
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# modelcontextprotocol/python-sdk

modelcontextprotocol/python-sdk is the official Python SDK for building Model Context Protocol (MCP) servers and clients, maintained under the `modelcontextprotocol` GitHub organization. It has been active since September 2024, carries an MIT license, and as of this assessment has roughly 24,000 stars and 422 open issues — signals of broad adoption and an actively used, actively triaged issue tracker (see [repository][1]).

MCP itself defines a standard protocol for connecting AI models to external tools, data sources, and context providers; this SDK is the reference Python implementation for building either side of that protocol (a server exposing tools/resources, or a client consuming them).

## Radar Assessment

Placed in **Tools / Assess / inner**.

This is the canonical, first-party SDK for a protocol that has become a de facto standard for agent-tool integration. Inner position within Assess reflects that maturity and adoption signal, even though this project has no first-person production use of it yet.

The gate to Trial is first-person use, not reputation: broad community adoption and an official maintenance backing describe a technology worth exploring, not one this project has proven out. Move to Trial once it is used to build or consume an MCP server in one of this project's own pipelines.

## References

[1]: https://github.com/modelcontextprotocol/python-sdk
