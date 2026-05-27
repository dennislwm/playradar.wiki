---
title: OpenHands
type: tool
created: 2026-05-26
last_updated: 2026-05-26
related: ["[[radar/tools/Cline]]", "[[radar/tools/Ollama]]"]
sources: ["https://github.com/OpenDevin/OpenDevin"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# OpenHands

Open-source autonomous AI software agent (formerly OpenDevin) that browses the web, reads and writes files, executes shell commands, and iterates on code with a web UI and Docker sandbox — the leading open-source alternative to Devin.

## What It Provides

OpenHands runs as a web application backed by a Docker-sandboxed agent. Given a task description, the agent plans and executes autonomously: it can clone repositories, modify files, run tests, fix errors, and search the web — looping until the task is complete or it encounters a blocking decision.

Key characteristics:

- **Autonomous operation** — longer-horizon tasks without per-step human approval; the agent handles multi-step plans internally
- **Docker sandbox** — all code execution is isolated in a container; no risk of the agent modifying the host environment
- **Multi-model backend** — supports GPT-4, Claude, Gemini, and local LLMs via Ollama
- **Web UI** — task definition, conversation, and file browser in a browser interface; no IDE dependency
- **Open-source** — Apache 2.0 licence; self-hostable; full system prompt visible and modifiable

## Relationship to Cline

Cline (also on this radar) and OpenHands occupy different positions on the autonomy spectrum:

| | Cline | OpenHands |
|---|---|---|
| Interface | VS Code extension | Web UI / API |
| Approval model | Per-step human approval | Autonomous until blocked |
| Use case | Supervised incremental edits | Longer-horizon autonomous tasks |
| Trust model | Low-trust, high-control | Higher-trust, lower friction |

Both support multiple LLM backends including Ollama for local operation.

## Radar Assessment

OpenHands sits in the **Assess** ring of the **Tools** quadrant, at inner position. First studied via the GitHub repository (2024-08-15). OpenHands is the leading open-source autonomous coding agent — distinct from Cline's approval-loop IDE model and complementary to it as a higher-autonomy track. Inner position reflects Docker-sandboxed local deployment, multi-model support, and a clear trial path. Remaining gate before Trial is a completed multi-step task (clone → modify → test → PR) executed autonomously with minimal intervention.
