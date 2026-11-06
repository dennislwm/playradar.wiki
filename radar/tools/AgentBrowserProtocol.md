---
title: Agent Browser Protocol
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[agent-browser]]", "[[Lightpanda]]", "[[Chrome DevTools MCP]]"]
sources: ["https://github.com/theredsix/agent-browser-protocol"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# Agent Browser Protocol

Agents that drive a browser over a remote protocol can act on a page that has already changed. [Agent Browser Protocol][repo] addresses this by putting an HTTP and MCP server inside the browser process itself, in a Chromium fork, aiming for deterministic automation. The README says there is no WebSocket and no Chrome DevTools Protocol session to manage.

It launches its own browser build, and the page does not say whether it can attach to a person's existing Chrome. The project reports 90.53% on Online Mind2Web, twice the token efficiency and twice the speed of Playwright MCP, and about 100 ms of overhead per action. The Online Mind2Web results are in a linked repository that was not checked. It starts with `npx -y agent-browser-protocol --mcp` and also offers a REST API on port 8222.

## Radar Assessment

Agent Browser Protocol is placed in **Assess** at the outer position. The repository is BSD-3-Clause licensed, was created on 2026-01-15, and had about 490 stars and 3 open issues when checked on 2026-11-06. The last push was 2026-06-06 and the releases list is empty. The headline benchmark is unverified. There is no first-person use.

## References

[repo]: https://github.com/theredsix/agent-browser-protocol "theredsix/agent-browser-protocol on GitHub"

- [repo]
