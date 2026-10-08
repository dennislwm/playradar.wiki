---
title: agent-manager
type: tool
created: 2026-10-08
last_updated: 2026-10-08
related: ["[[herdr]]", "[[Conductor]]", "[[Parallel Coding Agents with tmux]]", "[[tuios]]"]
sources: ["https://github.com/YoanWai/agent-manager"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# agent-manager

Running several coding agents at once usually means juggling terminal panes and checking each one to see whether it is working, finished or waiting for input. [agent-manager][repo] is a terminal interface written in Go that lists every agent session in one place with live status.

## Session Management

Each agent runs in its own persistent tmux session. Sessions are grouped into a foldable project tree. The person can send a quick prompt to a session without attaching to it, start a new agent in a group, revive a dead session on its existing conversation, or fork a conversation into a separate named session. It works with Claude Code, Codex, OpenCode, Gemini CLI and others, and reuses the logins, configuration and MCP servers already set up for those tools.

## Worktrees and Diff Review

Agents can run in their own git worktrees so parallel work does not collide. A full-file, syntax-highlighted diff view lets the person comment on lines, and the comments are sent back to the agent as one review prompt.

## Install and Limits

Installation is by Homebrew, an install script, `go install`, or prebuilt binaries. It runs on macOS and Linux, and on Windows through WSL2, and needs tmux 3.1 or later and git. The README lists cost tracking as not yet supported.

## Radar Assessment

agent-manager is placed in **Assess** at the inner position. It overlaps with several existing blips, notably [herdr] and [Conductor], and offers a tmux-native route with worktrees and review. The repository is Apache-2.0 licensed with about 577 stars and 65 open issues when checked, and was created on 2026-07-15. There is no first-person use.

## References

[repo]: https://github.com/YoanWai/agent-manager "YoanWai/agent-manager on GitHub"

- [repo]
