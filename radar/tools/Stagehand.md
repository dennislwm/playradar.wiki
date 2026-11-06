---
title: Stagehand
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[browser-use]]", "[[Steel]]", "[[agent-browser]]"]
sources: ["https://github.com/browserbase/stagehand"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# Stagehand

Teams that build browser automations find that scripts written against fixed page selectors break whenever a site changes. [Stagehand][repo] is a software development kit from Browserbase, available in TypeScript, Python and Go, that lets a developer mix plain-language steps (act, observe and extract) with ordinary Playwright-style page code, so only the fragile steps are handed to a model.

In local mode it launches Chrome with a profile directory that keeps cookies between runs. The README does not describe attaching to an already running browser profile. Browserbase also offers a hosted MCP server for it. The project claims twice the execution speed of an equivalent Playwright run on Browserbase's cloud, and gives no figures for that.

## Radar Assessment

Stagehand is placed in **Assess** at the center position. It is an SDK for building automations, not a skill that drives a person's own browser, so it overlaps only partly with a browser-control skill. The repository is MIT licensed, was created on 2024-03-24, and had about 26,000 stars and 418 open issues when checked on 2026-11-06. There is no first-person use.

## References

[repo]: https://github.com/browserbase/stagehand "browserbase/stagehand on GitHub"

- [repo]
