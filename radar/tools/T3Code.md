---
title: t3code
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# t3code

Running several coding agents means several terminals, several tools and no single view of the work. t3code gives one interface, on desktop, web and phone, for controlling those agents on the user's own machine.

## What It Does

The [repository README][repo] calls it the open-source control plane for coding agents. It runs Claude Code, Codex, Cursor, OpenCode and any agent that speaks ACP. Threads are shared across clients, each thread can use its own git worktree, and the app can open a pull request.

## Remote Access and Install

Remote access works over a LAN, Tailscale or "T3 Connect". Install options are Homebrew, winget, Scoop, AUR, Nix, a `.deb`, a curl install script, or `npx t3@latest`.

## Constraints

The repository's CONTRIBUTING.md says review capacity is limited and feature work needs an approved discussion first. The Releases section was empty when checked. The README's performance claims are self-reported. The [GitHub API][api] showed about 4,000 open issues and pull requests combined.

## Project Status

The repository was created on 2026-02-08 under the MIT license and had 59,919 stars when checked, according to the same API.

## Related Radar Entries

- [[Conductor]]: parallel agents in isolated workspaces on a Mac.
- [[AgentsInTheCloud]]: agents on a user-owned server.
- [[ParallelCodingAgentsTmux]]: running several agents with tmux.

## Radar Assessment

t3code is placed in Assess at inner position. It has very strong adoption and addresses a real coordination problem, and it overlaps with other Assess blips. The open-issue volume is high and no release version is visible. There is no first-person use, so the ring is Assess.

## References

[repo]: https://github.com/pingdotgg/t3code
[api]: https://api.github.com/repos/pingdotgg/t3code
