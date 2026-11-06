---
title: BrowserOS
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[agent-browser]]", "[[chrome-cdp-skill]]", "[[browser-use]]"]
sources: ["https://github.com/browseros-ai/BrowserOS", "https://www.browseros.com/"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# BrowserOS

Agents that use a fresh browser lack the person's accounts, and agents that use the person's everyday browser raise safety questions. [BrowserOS][site] takes a third route: a separate, free, open-source browser, described as one that "your agents drive with your logged-in accounts", into which the person can import logins from Chrome.

It runs locally on macOS, Windows and Linux. Coding agents such as Claude Code, Cursor and Codex connect to it through MCP. The site says it uses compact page snapshots instead of raw HTML, so automation uses fewer tokens, and it gives no numbers. The site does not state how the browser is controlled. It lists Y Combinator as a backer.

## Radar Assessment

BrowserOS is placed in **Assess** at the center position. Adopting it means switching to a different browser rather than extending the one already in use. The [repository][repo] is licensed AGPL-3.0, was created on 2025-05-18, and had about 14,300 stars and 132 open issues when checked on 2026-11-06. There is no first-person use.

## References

[site]: https://www.browseros.com/ "BrowserOS"
[repo]: https://github.com/browseros-ai/BrowserOS "browseros-ai/BrowserOS on GitHub"

- [site]
- [repo]
