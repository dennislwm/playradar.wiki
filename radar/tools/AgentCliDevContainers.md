---
title: Agent CLIs in VS Code Dev Containers
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# Agent CLIs in VS Code Dev Containers

A coding agent on a host machine can reach every file and credential the user can. Running the agent inside a per-repository container controls which tools it has installed and what it can see. A [post by Thomas Thornton][post], dated 2026-11-11, shows this for Claude Code, Codex and GitHub Copilot CLI.

## The Setup

A `devcontainer.json` adds a Node 24 feature and the Claude Code feature. A `post-create.sh` script installs the Codex and Copilot CLIs. Three named volumes keyed on the dev container ID keep each tool's configuration across rebuilds.

## Caveats

The author lists these limits:

- Credentials held in the operating system keyring do not persist.
- The mounted workspace is the real repository, so deletions by an agent reach the host.
- Outbound networking is unrestricted.
- The Anthropic feature tag does not pin the Claude Code version, so teams should pin versions.

The author also says he would not add a container where one host CLI is enough.

## Related Radar Entries

- [[DockerSandboxes]]: managed isolated environments for agents.
- [[Daytona]]: dev environments from devcontainer configurations.
- [[Vibe]]: Linux VMs to sandbox agents on macOS.
- [[AppleNativeContainers]]: containers on macOS without Docker Desktop.

## Radar Assessment

Agent CLIs in VS Code Dev Containers is placed in Assess at inner position. The setup uses standard dev container features and is quick to try. Isolation is partial, since the repository is mounted and the network is open. The source is one post with no updates, and there is no first-person use, so the ring is Assess.

## References

[post]: https://thomasthornton.cloud/github-copilot-claude-code-codex-vscode-dev-containers/
