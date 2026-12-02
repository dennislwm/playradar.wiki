---
title: Gortex
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# Gortex

AI coding agents often burn tokens reading whole files to find the few lines that matter, and they rarely know what else a change will break. Gortex is a local code-intelligence engine that indexes a codebase into a graph and serves precise answers to agents and editors, instead of raw file dumps.

## What It Does

Gortex parses source with tree-sitter (257 languages) and builds a graph of functions, classes, call chains, HTTP routes and cross-service contracts ([README][readme]). Semantic search is on by default. Language-server resolution is used for languages such as Python, TypeScript, Go, Rust, Java and Swift. The graph spans multiple repositories by default.

## Access and Safety Tools

One long-lived daemon serves three paths: a CLI, an MCP server (100+ tools), and an HTTP API. A file watcher keeps the graph current. Impact tools show the blast radius of a change, and `gortex prs` and `gortex review` triage and review pull requests against the graph. `gortex init` configures detected agents such as Claude Code, Cursor and Codex CLI.

## Limits

The "up to 50x fewer tokens" claim is the project's own benchmark and was not verified. The README documents telemetry as opt-in. Building from source needs Go and CGO for the tree-sitter bindings.

## Maturity Signals

The [repository][repo] was created on 2026-04-06 under Apache-2.0. At the time of review it had about 2,760 stars, 267 open issues, and commits within the previous day.

## Radar Assessment

Gortex is placed in Assess within Tools. It targets a concrete cost and safety problem for agent-driven coding, and its adoption signals are strong for a project under a year old. Efficiency claims are self-reported and no first-person production use has been confirmed, so the ring remains Assess.

## References

[readme]: https://github.com/zzet/gortex
[repo]: https://github.com/zzet/gortex
