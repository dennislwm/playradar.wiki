---
title: bm25s
radar_quadrant: Tools
radar_ring: Trial
radar_position: center
---

# bm25s

Keyword search over a document set is slow in pure Python and often needs a separate search server. [bm25s][repo] is a library that ranks documents with BM25 quickly, inside the application process.

## How it works

- It tokenizes the corpus and precomputes BM25 scores into sparse matrices, so a query becomes a fast lookup instead of a calculation.
- Optional features include stemming, stopword lists, several BM25 variants (Lucene is the default), save and load with memory-mapping, Hugging Face Hub integration, a command-line tool and an MCP server for LLM tools.
- Installation is `pip install bm25s`, with extras named core, full, cli and mcp.
- The bundled loader and command line read plain text, CSV, JSON and JSONL. PDF and DOCX need a separate extraction step.

## Performance and maturity

The README claims large speedups over the rank-bm25 library and throughput generally ahead of Elasticsearch on the BEIR benchmarks. It also reports that memory-mapping cut post-index memory on the NQ dataset from 4.36 GB to 0.49 GB. These are the author's own benchmarks. The project is MIT licensed, was [created on 2024-04-10][api], has about 1.8k stars and nine open issues, and is published on PyPI with an arXiv technical report.

Open issues include wrong-document reads under concurrent access ([#203][i203]) and a crash on stopword-only queries ([#214][i214]). Neither reproduced in a spike with 8 threads over 280 queries.

## In use here

bm25s is the search engine behind the /recall skill, which indexes this wiki's files for keyword lookup. In a spike on 441 articles, the install was 206 MB and indexing took about 0.13 seconds. 25 of 36 queries written to share few words with their target put the right article in the top three. The queries were written after reading the article descriptions, so the test is not blind. Measure Before You Vectorize and Search-based RAG describe the keyword-first approach this tool serves.

## Radar Assessment

bm25s sits in Trial, center position. The /recall skill is first-person use in the owner's own pipeline, which satisfies the Trial gate. Center rather than inner because two issues remain open (#203 and #214) and the evidence comes from a single user. It is not Adopt, because there is no broad, reservation-free use. Keyword retrieval is the starting point for local search, with the vector-based retrieval blips on this radar as the alternative.

## References

[repo]: https://github.com/xhluca/bm25s
[api]: https://api.github.com/repos/xhluca/bm25s
[i203]: https://github.com/xhluca/bm25s/issues/203
[i214]: https://github.com/xhluca/bm25s/issues/214
