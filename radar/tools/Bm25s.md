---
title: bm25s
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# bm25s

Keyword search over a document set is slow in pure Python and often needs a separate search server. [bm25s][repo] is a library that ranks documents with BM25 quickly, inside the application process.

## How it works

- It tokenizes the corpus and precomputes BM25 scores into sparse matrices, so a query becomes a fast lookup instead of a calculation.
- Optional features include stemming, stopword lists, several BM25 variants (Lucene is the default), save and load with memory-mapping, Hugging Face Hub integration, a command-line tool and an MCP server for LLM tools.
- Installation is `pip install bm25s`, with extras named core, full, cli and mcp.

## Performance and maturity

The README claims large speedups over the rank-bm25 library and throughput generally ahead of Elasticsearch on the BEIR benchmarks. It also reports that memory-mapping cut post-index memory on the NQ dataset from 4.36 GB to 0.49 GB. These are the author's own benchmarks. The project is MIT licensed, was [created on 2024-04-10][api], has about 1.8k stars and nine open issues, and is published on PyPI with an arXiv technical report.

## Radar Assessment

bm25s sits in Assess, inner position. Keyword retrieval complements the vector-based retrieval blips already on this radar. There is no first-person use and the benchmark figures are unverified, so it is worth exploring rather than trialling.

## References

[repo]: https://github.com/xhluca/bm25s
[api]: https://api.github.com/repos/xhluca/bm25s
