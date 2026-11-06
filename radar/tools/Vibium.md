---
title: Vibium
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[agent-browser]]", "[[Stagehand]]", "[[Chrome DevTools MCP]]"]
sources: ["https://github.com/VibiumDev/vibium"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# Vibium

A coding agent that changes a web application needs a way to check that the change works in a real browser. [Vibium][repo] presents itself as the verification layer for coding agents. It offers browser automation as a command-line skill and as an MCP server, and it talks to the browser over WebDriver BiDi.

Chrome is the default and Firefox is supported. It installs with `npm install -g vibium` followed by `vibium setup`, and has JavaScript, Python and Java libraries. The README says its run and check commands currently need the development build. The page quotes no benchmarks and does not say whether it can use a person's logged-in Chrome profile.

## Radar Assessment

Vibium is placed in **Assess** at the center position. It covers the same ground as other agent browser tools through an open standard, WebDriver BiDi, instead of the Chrome DevTools Protocol. The repository is Apache-2.0 licensed, was created on 2025-12-12, and had about 2,900 stars and 46 open issues when checked on 2026-11-06, with a push the same day. There is no first-person use.

## References

[repo]: https://github.com/VibiumDev/vibium "VibiumDev/vibium on GitHub"

- [repo]
