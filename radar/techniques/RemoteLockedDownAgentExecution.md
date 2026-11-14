---
title: Remote Locked-Down Agent Execution
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Remote Locked-Down Agent Execution

A coding agent running on a personal laptop inherits everything that laptop can reach: files, credentials and a network connection. It also stops when the lid closes. Remote locked-down agent execution moves the agent to a dedicated server with no open inbound ports, and wraps the work in a repeatable design-and-review routine. The pattern is documented in a [blog post by Marco Lancini][blog], dated 2026-11-12, which the author presents as his current practice and states is not a recipe.

## The Pattern

The server is a VPS built from Terraform and a cloud-init file, with no inbound firewall rules. Access goes through a Cloudflare Tunnel and Cloudflare Access, with SSH reaching the host through `cloudflared`. tmux with resurrect and continuum keeps sessions alive across reboots. The agent runs in the background in remote-control mode, with each session in its own git worktree. The author still reviews all generated code.

## Scoped Context

Rules live in a `CLAUDE.md` file in each relevant directory instead of one central rules folder. Claude Code loads the nested files as it touches those directories, and a shared workflow file is pulled in with `@` imports.

## Staged Workflow

Work moves through fixed stages: brainstorm, clarifying questions, then a design draft. A threat-modeling sub-agent turns the design into invariants with tests, and the plan is approved before any to-do list is written. Implementation sub-agents receive a self-contained brief covering the task, files, exact values and a verification command. Parallel implementers must work on disjoint file sets. A simplifier edits the diff first, then read-only reviewers for pattern, security and UI run in parallel.

## Bounded Verification

Fix rounds are capped at five before handing back to the human, and the handoff must say when a check could not run. The builder also challenges its own assumptions and deletes anything added beyond the request before review.

## Constraints

The post is a single practitioner account. It reports no metrics, and the infrastructure choices are specific to one cloud stack.

## Related Radar Entries

- [[AgentsInTheCloud]]: a packaged setup for running agents on an owned server.
- [[ParallelCodingAgentsTmux]]: running several agents at once with tmux.
- [[Conductor]]: parallel agents in isolated workspaces on a Mac.
- [[Vibetunnel]]: browser access to a running terminal session.

## Radar Assessment

Remote Locked-Down Agent Execution is placed in Assess at inner position. It answers a clear problem, agent access to a personal machine, with components that are individually well understood. The evidence is one author's blog post, with no confirmed first-person use in this wiki owner's production pipeline, so the ring is Assess.

## References

[blog]: https://blog.marcolancini.it/2026/blog-updated-ai-workflow/
