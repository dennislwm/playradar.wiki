---
title: Yab
type: tool
created: 2026-11-18
last_updated: 2026-11-18
related: ["[[agent-browser]]", "[[Chrome DevTools MCP]]"]
sources: ["https://yetanotherbrowser.com/"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# Yab

People who relied on Arc's spaces, pins and split-view workflow lost a maintained browser, and their AI assistants still live in separate apps. [Yab, short for Yet Another Browser][site], is a free Mac browser that keeps the Arc-style layout and imports bookmarks and settings from Arc, Dia, Chrome, Safari, Firefox and Brave.

It uses the WebKit engine already on the Mac, supports extensions from the Chrome Web Store, and blocks ads and trackers with uBlock Origin lists. Spaces, tabs and passwords sync between Macs, and the page states they are encrypted on the Mac before leaving it. An iPhone beta is available through TestFlight. It requires macOS 15.4 or later, is at version 0.47.10, and is free with no account.

For AI use, Yab drives the user's own Claude or ChatGPT inside browser tabs, signed in as the user, and asks before sending or paying. The page says no separate Yab account or AI bill is needed. Claude Code, Codex and Cursor can control Yab through MCP or a `yab` command.

Every claim above comes from the vendor's own page. No license, source repository, team details, release dates or independent reviews were found.

## Radar Assessment

Yab is placed in **Assess** at the center position. It is free, at an early 0.x version, and connects to coding-agent tooling already on the radar. There is no first-person use, and the only evidence is vendor marketing with no stated license or source, so the ring is Assess.

## References

[site]: https://yetanotherbrowser.com/ "Yab, Yet Another Browser"

- [site]
