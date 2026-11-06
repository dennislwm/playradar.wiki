---
title: Obscura
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[Lightpanda]]", "[[agent-browser]]", "[[invisible_playwright]]"]
sources: ["https://github.com/h4ckf0r0day/obscura"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# Obscura

Agents and scrapers that load many pages need a browser that starts fast and uses little memory. [Obscura][repo] is a headless browser engine written in Rust that runs real JavaScript through V8. It serves the Chrome DevTools Protocol at `ws://127.0.0.1:9222`, so Puppeteer and Playwright can connect, and it has an MCP server started with `obscura mcp`.

The project reports a page load of 85 ms against about 500 ms for headless Chrome, memory of 30MB against more than 200MB, and instant startup. These are self-reported, and the benchmarks live in a separate repository. The README says rendering may differ from Chromium. A hosted Obscura Cloud is a waitlist only.

## Radar Assessment

Obscura is placed in **Assess** at the center position. Like Lightpanda, it is a separate engine and cannot drive a person's own signed-in Chrome. The repository is Apache-2.0 licensed, was created on 2026-04-13, and had about 30,400 stars and 238 open issues when checked on 2026-11-06, which is a short history for that many issues. There is no first-person use.

## References

[repo]: https://github.com/h4ckf0r0day/obscura "h4ckf0r0day/obscura on GitHub"

- [repo]
