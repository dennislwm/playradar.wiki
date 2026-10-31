---
title: Persistent Multi-Agent Game Harness
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Persistent Multi-Agent Game Harness

Putting a language model into a game world takes more than a chat connection. The agent needs a way to act in the world, memory that survives restarts, and a way to work with other agents. A Persistent Multi-Agent Game Harness packages those three things so that long-running agent teams can be run and observed.

## The practice

- Connect agents to the game through a bot library, so they walk, mine, craft, build, fight and chat like regular players. The reference harness uses Mineflayer ([README][repo]).
- Store each agent's state on disk under its name, so restarting an agent with the same name resumes its session.
- Give each agent its own shell sandbox (E2B, Docker or a local folder) where it keeps notes and writes scripts that call its game tools.
- Define a team in one JSON file, with agents that can message each other and an optional shared machine.

## Reference implementation

[minecraft-agent-harness][repo] from yc-software is MIT-licensed and supports Claude, GPT, Gemini, OpenRouter and custom endpoints that speak the OpenAI Responses API. It can run against a bundled Paper 1.21.6 server, the user's own server, or Docker Compose. GitHub shows 70 stars, 1 open issue and a creation date of 2026-10-29 ([GitHub API][api]).

## Constraints

- When no E2B or Docker option is available, the shell defaults to a local folder and commands run as the user. The README suggests `--sandbox none` to remove shell access.
- Vision support is experimental.
- The project is days old.

## Radar Assessment

Persistent Multi-Agent Game Harness sits in Techniques, Assess, inner. It generalizes one repository into a reusable pattern of action tools, persistent state and per-agent sandboxes, which relates to [[NetHack Learning Environment (NLE)]], [[Docker Sandboxes]] and [[Per-Agent Execution Role Isolation]]. It stays in Assess because the project is new and there is no first-person use.

## References

[repo]: https://github.com/yc-software/minecraft-agent-harness
[api]: https://api.github.com/repos/yc-software/minecraft-agent-harness
