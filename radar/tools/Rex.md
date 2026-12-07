---
title: Rex
type: tool
created: 2026-12-07
last_updated: 2026-12-07
related: []
sources: ["https://www.superlogical.com/rex/download", "https://www.superlogical.com/rex/docs/"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# Rex

Long-running agent and build sessions die when a laptop sleeps or a connection drops. People then lose the state of the work and the history of the terminal.

## What It Is

Rex is a terminal app built on the libghostty core and combined with a multiplexer, as described in the [introduction][intro]. Sessions run on a Rex server, so they keep running after the user disconnects, and any device can pick them up. After a restart, sessions, tabs and panes return with their history, and programs such as Claude Code resume where they stopped.

## Agent and Automation Features

Programs can report whether they are working, waiting, finished or failed, and Rex shows this on tabs and in the session picker. A built-in skill lets Claude Code and Codex open tabs, run commands and read results. The [rex command line][cli] creates sessions, sends input to panes, captures output and offers machine-readable JSON output. Lua scripts and a single `init.lua` file handle automation and configuration.

## Platforms and Servers

Clients exist for Mac, iOS and Windows (alpha), and servers run on Linux, FreeBSD and Windows. Servers listen on a Unix socket by default and are reached over SSH or Tailscale. The [Linux install guide][linux] covers the install script and the three server modes.

## Requirements and Limits

The [download page][download] says Rex is free. The docs state no license and link to no source repository, so no star or issue figures exist. The docs say Rex collects no telemetry, which is a vendor statement. The community runs on a Discord beta.

## Radar Assessment

Rex is placed in **Assess** at the outer position. It addresses a real need for people who run coding agents in terminals. The evidence is limited to vendor documentation, the product is closed source and in beta, and there is no first-person use.

## References

[download]: https://www.superlogical.com/rex/download "Download Rex"
[intro]: https://www.superlogical.com/rex/docs/what-is-rex.md "What is Rex"
[cli]: https://www.superlogical.com/rex/docs/automate/cli.md "Rex CLI documentation"
[linux]: https://www.superlogical.com/rex/docs/linux/installation.md "Rex Linux installation"
