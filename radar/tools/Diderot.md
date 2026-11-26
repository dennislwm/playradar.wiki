---
title: Diderot
type: tool
created: 2026-11-26
last_updated: 2026-11-26
related: []
sources: ["https://github.com/bluesky-social/diderot"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# Diderot

An organisation's decisions are scattered across chat, tickets, documents and coding-agent sessions. People and agents struggle to find why something was done.

## What It Is

[Diderot][repo] is a self-hosted server from Bluesky that searches these sources and answers questions with citations, in Slack, over MCP or through an HTTP API. Each search is filtered to what the caller is allowed to see.

## Requirements and Limits

Search is vector-only, with no keyword index or reranker. The quickstart needs Docker and an OpenAI or Anthropic API key, and each question is sent to that provider with the text read to answer it. Other OpenAI-compatible endpoints, including local ones, can be added in the admin interface. Compatibility across versions is not guaranteed.

## Repository Signals

As of 2026-11-26 the repository has 56 stars and 7 open issues and pull requests. It was created on 2026-11-20 and is dual-licensed under MIT and Apache 2.0.

## Radar Assessment

Diderot is placed in **Assess** at the center position. Permission-filtered, cited answers address a common need, but the project is days old, changes without compatibility guarantees and has no first-person use.

## References

[repo]: https://github.com/bluesky-social/diderot "bluesky-social/diderot repository"
