---
title: sqlite-graph-memory
radar_quadrant: Tools
radar_ring: Trial
radar_position: center
---

# sqlite-graph-memory

Coding agents forget between sessions, and a notes vault is too large to paste into a prompt. [sqlite-graph-memory][repo] gives agents searchable memory over a folder of markdown or Obsidian notes, so they can pull in the relevant notes on demand.

## What it does

It is an MCP server and CLI for Claude Code, Cursor and Codex. Vector search finds entry notes, one-hop expansion along `[[wikilinks]]` adds their neighbours. The README describes SQLite as the only store, but the index it builds on disk is numpy and pickle files, and SQLite holds only the optional ledger. Reranking and personalized PageRank are opt-in. The README positions it as a search layer for a Karpathy-style LLM wiki.

The [MCP server source][src] exposes a single tool, `memory_recall`, which takes a query and a mode (`associative`, `direct` or `ab`). Claude Code launches the server as a stdio child process, one per session. The agent decides when to call the tool, and nothing is injected automatically. Indexing is manual: `sgm-index` re-embeds only new or changed notes. Embeddings are computed locally, and no embedding API calls appear in the package source. A Claude Code Stop hook is optional and only writes a per-turn ledger, using the [example hook configuration][hook].

## Maturity and caveats

The project is MIT licensed, was created on 2026-07-03, and has [14 stars and 8 open issues][api]. It is published on PyPI and the MCP Registry. The README calls it a pilot. Its headline numbers come from the maintainer's private vault of about 28,000 notes and cannot be checked externally. On the public benchmark, vector-only retrieval ranks ahead of graph mode (recall at 5 of 0.88 versus 0.85). A reranker lowered recall, so it is opt-in. One command prompts once per machine to star the repository, and `SGM_NO_STAR_PROMPT=1` turns that off.

A 14-axis comparison against bm25s, scored with the jev `score` shape, gave sqlite-graph-memory a mean of 2.02 against 2.38. It scored higher on persistence, reliability and future-proofing, and lower on dependencies, performance and library maturity. The scores are advice, and the scoring rubric was written by the reviewer.

One index directory holds one notes folder. Indexing a second folder with the same index directory replaces the first, so several wikis need one index each. The indexer has no exclude option beyond skipping dot-directories.

## Radar Assessment

The tool sits in Trial, center position, after the wiki's owner confirmed using it in a production workflow. It matches this wiki's own notes-plus-agents workflow, and recall over this wiki works with one global registration and a per-project index. Reservations remain: the project is early, adoption is low, the graph step has not beaten plain vector search on the public benchmark, each notes folder needs its own index, the indexer has no exclude option, and reindexing is manual. It is worth pursuing, but not yet recommended for broad use.

## References

[repo]: https://github.com/tonydzi/sqlite-graph-memory
[api]: https://api.github.com/repos/tonydzi/sqlite-graph-memory
[src]: https://github.com/tonydzi/sqlite-graph-memory/blob/main/src/sqlite_graph_memory/mcp_server.py
[hook]: https://github.com/tonydzi/sqlite-graph-memory/blob/main/examples/claude-code-stop-hook.json
