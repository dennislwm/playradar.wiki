---
title: agent-browser
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[browser-use]]", "[[Chrome DevTools MCP]]", "[[chrome-cdp-skill]]", "[[Lightpanda]]", "[[Obscura]]"]
sources: ["https://github.com/vercel-labs/agent-browser"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# agent-browser

Coding agents that need to use a website usually pay for it twice: once in slow round trips and again in tokens spent reading raw page markup. [agent-browser][repo] is a command-line tool from Vercel Labs that gives an agent a compact snapshot of a page, with a short reference such as `@e1` beside each clickable element, so the agent can act without reading the full page.

A background process controls Chrome over the Chrome DevTools Protocol. By default it starts its own copy of Chrome for Testing. It can instead attach to a Chrome that is already running, using the `--cdp` or `--auto-connect` options, which is the route to an existing signed-in browser session. It can also drive the lighter engines Lightpanda and Obscura, or a cloud browser provider. It installs through npm or Homebrew, adds an agent skill with `npx skills add vercel-labs/agent-browser`, and runs as an MCP server with `agent-browser mcp`.

The repository page quotes no benchmarks. A separate vendor comparison published by [Browser Use][bu] reports 3.0 tasks per 10 million tokens for agent-browser, against 4.7 for the vendor's own Browser Harness, and that figure is self-published.

## Radar Assessment

agent-browser is placed in **Assess** at the inner position. The repository is Apache-2.0 licensed, was created on 2026-01-11, and had about 46,000 stars and 492 open issues when checked on 2026-11-06, with a push the same day. It is the candidate that most closely matches a skill that drives a user's own Chrome, because it can attach to a running browser. There is no first-person use and no published accuracy evidence, so the ring is Assess.

## References

[repo]: https://github.com/vercel-labs/agent-browser "vercel-labs/agent-browser on GitHub"
[bu]: https://browser-use.com/ "Browser Use"

- [repo]
- [bu]
