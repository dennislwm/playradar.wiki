---
title: dsh-superagent-prototype
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# dsh-superagent-prototype

Coding agents usually demand attention: someone has to prompt them, watch them and clean up after them. dsh-superagent-prototype aims to get coding work done on one GitHub repository while asking as little of a team's attention as possible.

## What it does

The [repository README][repo] describes a proactive agent packaged for DeepSeek Harness. It acts only when an authorized person asks, or when a rule the team wrote permits it. It opens a work item, carries it out in its own session and directory, and replies in the original conversation, for example with a pull request. Requests can also arrive through Feishu. A web panel lists items that need a human.

## Controls and caveats

According to [SETUP.md][setup], requests are limited to an allowlist of GitHub logins that starts with the operator only. Auto-merge is off by default, and the agent never enables it under its own account. An "observe" accept mode records proactive work without performing it. Setup needs a dedicated GitHub account for the agent, Node.js 22.19 or newer, pnpm, git, tmux, Python, the GitHub CLI and a model provider.

The README states that this is a research prototype and not an official DeepSeek product. It may contain bugs, and the published version differs from the internal one. The repository is MIT-licensed, was created on 2026-10-31 and has about 18.1k stars.

## Radar Assessment

The tool sits in Assess, outer position. It is very new and has drawn high attention, but it is a prototype with an involved setup. The allowlist and observe-mode controls are the parts most worth studying. There is no first-person production use yet.

## References

[repo]: https://github.com/deepseek-ai/dsh-superagent-prototype
[setup]: https://github.com/deepseek-ai/dsh-superagent-prototype/blob/main/SETUP.md
