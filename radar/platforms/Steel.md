---
title: Steel
radar_quadrant: Platforms
radar_ring: Assess
radar_position: inner
---

# Steel

AI agents that work on websites need a real browser to navigate, click, type and log in. Running and maintaining a fleet of browsers is hard, and sites block bots and present CAPTCHAs. [Steel][steel] is browser infrastructure for agents: an API that starts and controls many real cloud browser sessions at once.

## What it offers

- A sessions API that starts a cloud browser in about a second and exposes a standard CDP WebSocket URL, so Playwright, Puppeteer or Selenium can connect with no agent required.
- Profiles that keep cookies, logins and state across runs, so agents do not sign in again.
- Session traces as readable steps, a live viewer, and full-resolution recordings and replays.
- Human takeover for steps such as 2FA or payments, with control handed back to the agent afterward.
- Stealth features: per-session fingerprint rotation, human-like mouse movement, CAPTCHA solving, and residential or datacenter proxies.
- Python and Node.js SDKs, a REST API, a CLI, and skills for coding agents such as Claude Code and Codex.

## Open source and managed

The server, Steel Browser, is open source and can be self-hosted. Its repository, [steel-browser][repo], is licensed under Apache-2.0 and shows 7893 stars, 77 open issues and a creation date of 2024-11-01. The Steel page does not name the license or link that repository in the text read here, so the connection is inferred from the name. Steel Cloud is the managed version that adds scale, stealth, proxies and CAPTCHA solving. The page lists a Launch plan with $30 in free credits and then usage-based billing, a Scale plan at $250 per month plus usage, and custom Enterprise pricing, including a self-hosted option called Steel Outpost.

## Constraints

- Stealth, proxies and CAPTCHA solving belong to the managed tier.
- The feature and pricing claims come from the vendor's own page.
- The open-source repository has 77 open issues.

## Radar Assessment

Steel sits in Platforms, Assess, inner. It is a hosted service that sits under browser-driving tools such as [[browser-use]], [[Chrome DevTools MCP]] and [[pydoll]]. It stays in Assess because the evidence is vendor documentation and repository metadata, with no first-person production use.

## References

[steel]: https://steel.dev/
[repo]: https://github.com/steel-dev/steel-browser
