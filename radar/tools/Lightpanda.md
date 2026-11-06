---
title: Lightpanda
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[Obscura]]", "[[agent-browser]]", "[[Steel]]"]
sources: ["https://github.com/lightpanda-io/browser"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# Lightpanda

Running many headless Chrome instances for agents or scraping is costly in memory and time. [Lightpanda][repo] is a headless browser written from scratch in Zig, described as not a Chromium fork. It uses V8 for JavaScript, libcurl for network requests and html5ever for parsing.

It serves the Chrome DevTools Protocol and WebDriver BiDi, so Puppeteer and Playwright can connect to it, and it has an MCP server started with `lightpanda mcp`. The project reports a benchmark of 933 pages on an AWS EC2 m5.large: about 123MB of peak memory against 2GB, and 5 seconds against 46 seconds for 100 pages, compared with Chromium. Those numbers come from the project. Telemetry is on by default, builds install from a nightly tag, and Windows is supported only through WSL2.

## Radar Assessment

Lightpanda is placed in **Assess** at the center position. It is a separate browser engine, so it cannot drive a person's own signed-in Chrome, and it sits at a different layer from a browser-control skill. The repository is AGPL-3.0 licensed, was created on 2023-02-07, and had about 41,400 stars and 83 open issues when checked on 2026-11-06. There is no first-person use.

## References

[repo]: https://github.com/lightpanda-io/browser "lightpanda-io/browser on GitHub"

- [repo]
