---
title: ctxd
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
created: 2026-11-05
last_updated: 2026-11-05
tags: [agents, mcp, context, filesystem, local-first]
source_url: https://github.com/ctxd-dev/ctxd
---

# ctxd

ctxd is an open-source tool that lets an AI agent read the current contents of folders the user chooses, addressed as ordinary file paths. The project describes itself as [local context infrastructure for AI agents][repo].

## The Problem It Solves

Agents that work from pasted copies of files or from ranked search snippets can act on stale text, and they cannot tell when a result was cut short. ctxd takes a different route. It gives the agent current file content together with the bounds of what was returned and an identity for the content, so a caller can see when output was truncated or has changed. The documentation states that it [is not a semantic-search index and does not hide the file tree behind ranked chunks][overview]. For a product team, the outcome is an agent that answers from the real, present state of a document set rather than from a snapshot.

## How It Works

The tool has two parts. A store called ctxfs holds indexed content and exposes it as filesystem-shaped paths. An optional local tracker watches only the folders the user adds and sends their content to the store. Agents can then list directories, match path patterns, read whole files or line ranges, and search with regular expressions. The [REST reference][api] lists these operations as stat, ls, tree, glob, read, read-lines and grep.

The command line is documented in the [quickstart][quickstart]. An MCP endpoint is documented in the API reference, but the exact MCP tool names were not published on the pages read. A Python SDK is mentioned in the repository description, but no SDK usage was visible, so that interface is unverified.

## Security and Limits

Access to the store uses scoped bearer tokens, and serving beyond the local machine requires TLS. The [security documentation][security] states that the store is a single namespace with scoped credentials and is not a multi-tenant security boundary. Reads are capped at 5,000,000 bytes per call, and search has a default two-second timeout.

## Maturity Signals

The repository is MIT licensed and was created on 2026-04-29. At the time of writing it had 59 stars, 5 forks and 7 open issues, with a [last push on 2026-11-04][ghapi]. No GitHub releases were published, and the PyPI listing could not be checked.

## Relationship to Other Radar Entries

ctxd sits alongside other agent context tools such as [[context7 MCP]] and [[mcp-knowledge-graph]], and it is delivered over the [[Model Context Protocol (MCP)]]. Where those supply documentation or memory, ctxd supplies the user's own working files.

## Radar Assessment

ctxd is placed in Tools / Assess / center. It addresses a concrete problem, stale or truncated context for agents, with a clear and documented design. The repository is young, has no published releases, and the MCP and Python interfaces are not fully documented. No first-person production use has been confirmed, so the ring is Assess. Moving to Trial requires use in the user's own agent pipeline at least once.

## References

[repo]: https://github.com/ctxd-dev/ctxd
[overview]: https://github.com/ctxd-dev/ctxd/blob/main/docs/public/overview.md
[api]: https://github.com/ctxd-dev/ctxd/blob/main/docs/public/api.md
[quickstart]: https://github.com/ctxd-dev/ctxd/blob/main/docs/public/quickstart.md
[security]: https://github.com/ctxd-dev/ctxd/blob/main/docs/public/security.md
[ghapi]: https://api.github.com/repos/ctxd-dev/ctxd
