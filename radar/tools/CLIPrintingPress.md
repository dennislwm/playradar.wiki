---
title: CLI Printing Press
type: tool
created: 2026-05-19
last_updated: 2026-05-19
related: ["[[Playradar]]", "[[radar/platforms/ModelContextProtocol]]"]
sources: ["https://github.com/mvanhorn/cli-printing-press"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# CLI Printing Press

A Go-based generator that produces production-ready CLI applications and MCP servers from API specifications. Reads official API docs, studies competing tools, and emits a complete Cobra CLI with local SQLite caching and agent-optimised output.

## What It Generates

From an OpenAPI spec, HAR file, or live browser traffic capture, the tool produces:

- A Cobra-based CLI with auto-JSON piping and typed exit codes
- An MCP server alongside the CLI (no separate scaffold step)
- Domain-specific SQLite tables with FTS5 full-text search and incremental sync
- Compound analytical commands derived from competitor feature analysis

Three production CLIs ship as references: `espn-pp-cli` (sports), `flight-goat` (travel), and `linear-pp-cli` (project management).

## Agent-Native Design

The output CLIs are explicitly designed for autonomous agent consumption, not human interactive use:

| Pattern | Mechanism |
|---|---|
| Format detection | Auto-JSON when piped; no explicit `--json` flag |
| Token reduction | `--compact` mode cuts output 60–80% |
| Safe exploration | `--dry-run`, `--stdin`, `--select` flags |
| Error recovery | Typed exit codes allow agents to branch without parsing stderr |
| Offline search | FTS5 SQLite index removes round-trips for repeated queries |

## Generation Phases

The tool operates through five phases driven by a Claude Code skill:

1. **Specification resolution** — OpenAPI, HAR, or browser traffic capture
2. **Competitor analysis** — catalogs every competing tool's features and identifies non-obvious API reframings
3. **Code generation** — CLI + MCP server with all absorbed competitor features plus compound commands
4. **Scorecard verification** — two-tier scoring (infrastructure correctness + domain correctness)
5. **Dogfood validation** — structural self-test and optional live read-only API calls

## Installation

```
go install github.com/mvanhorn/cli-printing-press/v4/cmd/printing-press@latest
```

Requires Go 1.26.3+ and Claude Code. Claude Code skills install via GitHub CLI or npm.

## Project Maturity

2,200+ GitHub stars, 211 forks, 61 releases as of May 2026 (latest: v4.9.0). Written in Go (83.9%) with Go Templates (14.3%). MIT licensed. 1,069 commits on main.

## Radar Assessment

CLI Printing Press sits in the **Assess** ring of the **Tools** quadrant, at inner position. First studied via the GitHub repository on 2026-05-19; no personal use. The generator is mature (61 releases, 2.2K stars) and already depends on Claude Code, which is active in this stack, making the prerequisite cost zero. The MCP server generation output maps directly to the [[radar/platforms/ModelContextProtocol]] blip: trialling one tool would advance both. Inner position reflects a clear, low-friction path to trial — `go install` plus an existing OpenAPI spec is the full prerequisite — and strong applicability to any project wrapping an external REST API. The remaining gate before Trial is a first completed CLI generation from a real API spec.
