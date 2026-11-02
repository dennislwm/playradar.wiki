---
title: PMS
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# PMS

Finding a note later fails in two ways. Keyword search misses notes that use different words, and semantic search can miss exact terms. Clipped web articles also end up scattered across tools. PMS is a small search engine for personal Markdown notes that runs both kinds of search and merges the results, and it can save web pages as Markdown.

## How it works

In [PMS][repo], keyword ranking (BM25) and vector similarity are fused with Reciprocal Rank Fusion. The chunker never splits a code block, prefers heading boundaries, and prefixes each chunk with its heading path before embedding. A web clipper saves pages as Markdown with YAML frontmatter, and file changes are detected by SHA-256 hash so notes can be edited in any editor and re-synced.

## Components

- A Python library and a FastAPI web UI for browsing collections, clipping URLs and searching.
- A single SQLite file holding metadata, the full-text index and the vectors.
- CPU-only ONNX embeddings (bge-small, about 130MB), with no GPU or LLM API calls.

## Origin

PMS is an early personal project under the MIT license, created on 2026-10-30, with 3 commits, no stars and no forks. The README positions it as a lighter alternative to qmd. A linked [blog post][blog] covers the design lessons, including a 17-document index that grew to 374MB.

## Radar Assessment

PMS sits in Assess, outer position. The approach is sound and low-resource, and it is the lightweight option beside qmd. It is days old with no users and no first-person use, so it is worth watching rather than trying seriously.

## References

[repo]: https://github.com/benjaminetienne/PMS
[blog]: https://benjaminetienne.com/blog/a-personal-markdown-search-engine/
