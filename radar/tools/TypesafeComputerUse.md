---
title: typesafe-computer-use
type: tool
created: 2026-11-06
last_updated: 2026-11-06
related: ["[[jev-ultrafast]]", "[[agent-browser]]"]
sources: ["https://github.com/awlevin/typesafe-computer-use"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# typesafe-computer-use

Computer-use agents that send a screenshot to a large model for every step are slow and expensive. [typesafe-computer-use][repo] is a macOS command-line tool that reads the screen using text recognition and the accessibility tree, asks a small TypeSafe classifier which action comes next, and then clicks with the real mouse and keyboard.

The README reports about $0.0002 per decision against $0.032 for Claude Opus 5 with a bare screenshot, a latency of 0.13 to 0.38 seconds against 5.2 seconds, and about 1.5 seconds per end-to-end step. These are the author's figures, and the page gives no OSWorld results. It needs Screen Recording and Accessibility permissions and a `TYPESAFE_API_KEY` for the hosted classifier. A Chrome mode that reads the page through the DevTools protocol is described in a separate document.

## Radar Assessment

typesafe-computer-use is placed in **Assess** at the outer position. It is labelled Beta with 0.x releases and depends on a hosted service. The repository is MIT licensed, was created on 2026-09-16, and had about 1,300 stars and 41 open issues when checked on 2026-11-06, with the last push on 2026-09-29. There is no first-person use.

## References

[repo]: https://github.com/awlevin/typesafe-computer-use "awlevin/typesafe-computer-use on GitHub"

- [repo]
