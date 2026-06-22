---
title: FireRed-OpenStoryline
type: tool
created: 2026-06-22
last_updated: 2026-06-22
related: ["[[radar/tools/EditMind]]", "[[radar/tools/Yapsnap]]", "[[radar/tools/Sentrysearch]]", "[[radar/techniques/SelfImprovingAgentHarness]]", "[[radar/techniques/BuildingEffectiveAgents]]"]
sources: ["https://github.com/FireRedTeam/FireRed-OpenStoryline"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# FireRed-OpenStoryline

FireRed-OpenStoryline is an open-source LLM-powered video editing agent that translates natural language instructions into editing operations via an MCP (Model Context Protocol) server backbone. The agent interprets user intent, plans a sequence of steps, and orchestrates MoviePy and FFmpeg tool calls to produce edited video output. Built on LangChain with a FastAPI/Uvicorn web interface. Requires Python 3.11+ and Conda; a Docker image is available. Licensed Apache 2.0. The repository had approximately 3,000 stars and 347 forks as of June 2026, with active development since early 2026.

## Architecture

The system centers on an MCP server (`src/open_storyline/mcp/`) that exposes editing tools the LLM planner calls during task execution. Three layers operate together: an LLM planning layer that interprets conversational directives, video processing nodes (`src/open_storyline/nodes/`) that wrap MoviePy and FFmpeg operations, and an agent skills library (`src/open_storyline/skills/`) that stores reusable workflows. Agent memory and state persist in `src/open_storyline/storage/`. The entry point is `agent.py`.

This constitutes a genuine agent loop: the LLM plans, calls tools, receives results, and refines -- rather than executing a fixed pipeline.

## Supported Editing Operations

- Clip cutting, swapping, and resequencing via natural language
- Script editing with control over tone, font, color, stroke, and positioning
- AI-generated transitions derived from ending and opening frames plus a natural language description
- Beat-synced background music placement with mood-based auto-recommendation
- ASR-based rough cut (added March 2026): automatic removal of filler words, disfluencies, and repeated sentences, with timestamp-aligned segmentation using local `torchaudio` inference

## Reusable Skills

Complete workflows can be saved as named Skills. Swapping in new media and invoking a Skill replicates the full editing style without re-specifying instructions. Skills are compatible with Claude Code, OpenClaw, and experimentally with Codex, making them composable within broader agent systems.

## Production Signals

Eight demo video styles are showcased: Zhongcao Style, Humorous Style, Product Picks, Artistic Style, Unboxing, Talking Pet, Travel Vlog, and Year-in-Review. Live demos run on HuggingFace and ModelScope. Demos in the second row use the Xiaohongshu "AI Clip" asset library, indicating real-world platform adjacency. The project is featured on HelloGitHub. As of June 2026 the repository had 17 open issues, 7 open pull requests, and 50 commits.

## Gaps

No face detection or object detection features are present. Time-lapse is not documented as a supported operation. Direct timestamp-based navigation by user input is not described; timestamp handling is ASR-driven rather than query-driven.

## Radar Assessment

Placed in **Tools / Assess / inner**.

FireRed-OpenStoryline is the only open-source tool on the radar with a confirmed agent loop for video editing. The MCP architecture, reusable Skills, and Claude Code compatibility make it directly composable with existing agent infrastructure. The inner position reflects that the use case (AI-directed video editing via natural language) is immediately relevant to anyone building video workflows, and the tool is further along than most Assess-ring entries: working demos exist, a Docker image is available, and the ASR rough-cut feature adds a production-useful primitive.

The ring stays at Assess because the project is 50 commits old with no confirmed external production deployments, face and object detection are absent, and the 17 open issues and 7 open PRs suggest active early-stage churn. Distinct from [[radar/tools/EditMind]], which indexes and semantically searches video libraries but does not expose an agent loop or perform editing; and from [[radar/tools/Yapsnap]], which is a single-command transcription primitive. FireRed-OpenStoryline is the most capable of the three for end-to-end agentic video editing.

Trial gate: a confirmed production workflow using the agent loop and at least one reusable Skill to edit and export real footage, with documented evidence that natural language directives produced the final edit without manual FFmpeg intervention.
