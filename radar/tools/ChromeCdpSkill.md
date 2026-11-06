---
title: chrome-cdp-skill
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[agent-browser]]", "[[Chrome DevTools MCP]]", "[[rodney]]"]
sources: ["https://github.com/pasky/chrome-cdp-skill"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# chrome-cdp-skill

An agent that can only open a fresh, empty browser cannot see the pages a person is already signed in to. [chrome-cdp-skill][repo] is an agent skill with a small Node command-line tool that lets an agent work in the Chrome the person already uses, including tabs that are already open.

It connects straight to Chrome's remote debugging socket, without Puppeteer, and runs one background process per tab. Chrome shows an "Allow debugging" prompt once per tab, and the person enables the feature at `chrome://inspect/#remote-debugging`. It needs Node.js 22 or later. The README claims it handles more than 100 open tabs where Puppeteer-based tools often time out, and gives no benchmark for that.

## Radar Assessment

chrome-cdp-skill is placed in **Assess** at the inner position. It is the narrowest match to the job of a browser skill tied to the person's real, logged-in Chrome. The repository is MIT licensed, was created on 2026-03-13, and had about 3,300 stars and 14 open issues when checked on 2026-11-06. The last push was 2026-06-28, so it was less active than the other candidates in the same comparison. There is no first-person use.

## References

[repo]: https://github.com/pasky/chrome-cdp-skill "pasky/chrome-cdp-skill on GitHub"

- [repo]
