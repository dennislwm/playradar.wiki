---
title: PaperPilot
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# PaperPilot

Giving an AI agent PDF abilities often means uploading documents to a cloud service. [PaperPilot][repo] is a Rust document toolkit that runs locally, so files stay on the user's machine.

## What it does

- Organize and layout: merge, split, rotate, delete, reorder and extract pages, plus booklet imposition, N-up grids and poster tiling.
- Optimize: lossy compression, stream deduplication and CMYK safety guards.
- Extract and ingest: structured text, Markdown table detection, an Open-WebUI/Apache Tika-compatible ingestion endpoint and pure-Rust OCR.
- Security and analysis: watermarking, signature validation and removal, PII scanning and deep sanitizing.
- Office data: Excel to JSON and Excel to CSV.

## Surfaces

The same engine is exposed as an MCP server for coding agents and desktop AI clients, a CLI, a browser tool compiled to WASM, a Tauri and Svelte desktop app, and a local REST API on port 7823.

## Maturity and license

The project is at version 0.6. The [GitHub API][api] reports 634 stars, no open issues and a creation date of 2026-09-28. The Community Edition in the repository is Apache 2.0. A separate Enterprise Edition with SSO, RBAC, audit logs and DLP is developed outside the repository.

## Radar Assessment

PaperPilot sits in Assess, center position. The local-first design and MCP surface suit agent workflows, but the project is weeks old, the README states no stability guarantee, and there is no first-person use.

## References

[repo]: https://github.com/KrushnaVardhanReddy/PaperPilot
[api]: https://api.github.com/repos/KrushnaVardhanReddy/PaperPilot
