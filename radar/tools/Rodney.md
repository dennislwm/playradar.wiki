---
title: rodney
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# rodney

Scripting a multi-step browser session from the shell usually means starting a fresh browser for every command. [rodney][repo] is a Go command-line tool by Simon Willison that avoids this: `rodney start` launches a headless Chrome that keeps running, and each later command (open a URL, run JavaScript, stop) connects to the same Chrome, so tabs persist between commands. `rodney connect host:9222` attaches to an existing Chrome that exposes a remote debugging port instead. It drives Chrome through the rod library over the Chrome DevTools Protocol and uses its own profile directory by default. It builds with Go 1.21 or later and needs Chrome or Chromium installed.

## Radar Assessment

rodney is placed in **Assess** at the inner position. It is a thin, shell-friendly way to script Chrome. The repository is Apache-2.0 licensed, was created on 2026-02-09, and had 762 stars and 35 open issues when checked on 2026-11-06, with the last push on 2026-03-12. There is no first-person use. An earlier version of this article described a Markdown-returning fetch tool with JavaScript off by default. The README does not support that description, and it was corrected on 2026-11-06.

## References

[repo]: https://github.com/simonw/rodney "simonw/rodney on GitHub"

- [repo]
