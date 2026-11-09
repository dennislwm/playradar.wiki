---
title: codex-plugin-cc
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# codex-plugin-cc

codex-plugin-cc is an OpenAI-published plugin that lets a Claude Code user hand code reviews and delegated tasks to Codex without leaving Claude Code. It adds slash commands for review, adversarial review, rescue, transfer, status, result, cancel and setup, plus a `codex:codex-rescue` subagent, [according to its README][readme].

## Radar Assessment

A developer who relies on one AI coding agent gets one opinion. Checking that agent's work with a second, independent model normally means copying context between two separate tools, which is slow enough that it often does not happen.

The plugin removes that step. It provides a read-only second-opinion review of current changes or a branch, a steerable "adversarial" review that challenges design choices and hidden assumptions, and a way to delegate bug investigation or fixes to Codex as a background job. Jobs can be checked with status and result commands and resumed directly in Codex. The plugin wraps the local Codex CLI and app server, so it reuses the user's existing Codex login and configuration rather than running a separate runtime. It requires a ChatGPT subscription (including Free) or an OpenAI API key, and Node.js 18.18 or later. Usage counts against the user's Codex limits.

An optional review gate uses a Stop hook to run a Codex review on Claude's response and block the stop if issues are found. The README warns that this can create a long-running loop and drain usage limits quickly.

The repository shows [34,995 stars, 544 open issues, an Apache-2.0 license and a creation date of 2026-03-30][repo]. The latest release found at review time was [v1.0.6, published 2026-07-08][releases].

The ring is Assess because there is no confirmed first-person production use, and external adoption does not meet the Trial gate. The center position rather than inner reflects strong adoption weighed against a large open-issue count, usage-limit exposure from the review gate, and a dependency on a second vendor's subscription.

## References

[readme]: https://github.com/openai/codex-plugin-cc#readme
[repo]: https://github.com/openai/codex-plugin-cc
[releases]: https://github.com/openai/codex-plugin-cc/releases
