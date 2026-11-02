---
title: qmd
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# qmd

Notes, meeting transcripts and documentation pile up as Markdown files, and finding the right one later is hard. Keyword search misses notes that use different words, and cloud search means sending private material to another service. qmd is a command-line search engine that indexes these files and searches them entirely on the user's own machine.

## How it works

In [qmd][repo], three search modes are available: keyword search, semantic (meaning-based) search, and a hybrid mode that expands the query and reranks results with a local language model. Directories are grouped into named collections, and short descriptions attached to paths help the models choose better results. Documents can declare metadata in their frontmatter, and searches can filter on it.

## Components

- A command-line tool and a Node.js/Bun library for embedding search in other applications.
- An MCP server (over stdio or HTTP) and a Claude Code plugin, so AI agents can search the same notes.
- An optional code-aware mode that splits source files at function and class boundaries, and a benchmark command for comparing backends.
- Local models of roughly 300MB, 640MB and 1.1GB for embeddings, reranking and query expansion.

## Origin

qmd is open source under the MIT license, written in TypeScript for Node.js 22 or later, or Bun. The repository was created on 2025-12-08 and has about 30.8k stars and about 125 open issues. The README notes some rough edges, such as the benchmark reporting zeros without a warning when a fixture's collection is not indexed.

## Radar Assessment

qmd sits in Assess, inner position. It has a large community and a ready path for agent use through MCP, which makes it a strong candidate for exploration. There is no first-person use yet, so it stays in Assess. It overlaps with the keyword-only bm25s and the vector-focused LEANN, both already on the radar, and adds a combined local pipeline with reranking.

## References

[repo]: https://github.com/tobi/qmd
