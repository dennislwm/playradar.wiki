---
title: Kensaku
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# Kensaku

People often remember what a file contained rather than what it was called, such as a PDF about database indexing or a screenshot of an error message. [Kensaku][ks] is a free, open-source, local-first desktop launcher for Windows, macOS and Linux that finds files from that partial memory by searching names, text inside documents and images, and the meaning of the query, all on the user's machine.

## What it does

- The user picks watched folders and exclusions. Each file is read once and feeds a name index and a text index, and later updates are incremental.
- It reads PDF, DOCX, EPUB, spreadsheets, code and logs, with CJK text support, and uses OCR for text in images.
- Results update as the user types. Fuzzy matching tolerates typos, natural-language dates such as "last week" work, and a query syntax (`type:pdf`, `modified:7d`, `size:>10mb`) allows precise searches.
- It runs in the system tray and opens with a global keystroke.

## Agent access

`kensaku-cli mcp` exposes the local index to MCP-compatible clients such as Claude or Cursor. Access is read-only by default. An HTTP mode listens on loopback only and requires a bearer token.

## Constraints

- The index contains file names and extracted text, and the documentation warns about this. There is no telemetry, account or cloud search.
- Version 1.0.6 builds are not code-signed, so macOS and Windows show security warnings. The auto-updater is not wired up. Windows has had the most testing.
- The project's Linux benchmark reports 1.3 ms average filename search across about 100,000 files.
- MIT license. GitHub shows 314 stars, 10 open issues and a creation date of 2026-10-24 ([repository][api]).

## Radar Assessment

Kensaku sits in Tools, Assess, inner. A local index with a read-only agent interface suits personal document search without sending files to a cloud service, and it relates to [[Bm25s]] and [[Measure Before You Vectorize]]. It stays in Assess because the project is a week old, the benchmarks are the project's own, and there is no first-person use.

## References

[ks]: https://github.com/yjid/kensaku
[api]: https://api.github.com/repos/yjid/kensaku
