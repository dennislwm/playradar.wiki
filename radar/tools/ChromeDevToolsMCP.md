---
title: Chrome DevTools MCP
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# Chrome DevTools MCP

Chrome DevTools MCP is an official Google project that exposes Chrome DevTools capabilities as MCP tools for AI coding agents. It enables agents to inspect and manipulate the DOM, execute JavaScript in the browser context, take screenshots, monitor network requests, and interact with the Chrome DevTools Protocol — all via the standard MCP interface that AI assistants already understand.

## Radar Assessment

AI coding agents working on frontend code face a gap: they can read and write files but cannot directly observe how the browser interprets those files. Chrome DevTools MCP closes this gap by giving agents structured access to a running browser session. An agent can request a screenshot, inspect an element's computed styles, check console errors, or monitor network calls — the same operations a developer performs manually in DevTools — without a separate browser automation layer.

Placed in Assess at inner position because frontend development and debugging are common AI agent workflows, and structured browser observation is a meaningful capability upgrade over file-editing alone. The inner position reflects that developers using AI coding agents for frontend work should evaluate this now. It is distinct from Herd (browser automation for task execution) and carbonyl (terminal browser rendering) — Chrome DevTools MCP is specifically about giving agents the inspection and debugging interface that developers use, not about driving user-facing browser interactions.
