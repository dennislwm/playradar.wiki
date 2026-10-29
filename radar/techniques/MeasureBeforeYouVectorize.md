---
title: Measure Before You Vectorize
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Measure Before You Vectorize

Anyone who wants an AI assistant to search their own folders is often told to build a vector index first. That means heavy software, a model to host and a re-indexing routine, all before anyone knows whether plain keyword search was already good enough. Measure Before You Vectorize reverses the order: start with fast keyword search, record the queries where it fails, and add meaning-based search only when those records show the extra upkeep pays for itself.

## The practice

- Index the folders with a keyword engine such as [bm25s][bm25s], which ranks documents by word matches inside the application and needs no model.
- Keep one canonical corpus with a stable id per chunk (file path plus chunk number), so the retrieval backend can be replaced without re-reading the folders.
- Log each query where the right document was not near the top, with the top score and the gap between the first and second result.
- Move to a hybrid layer such as [txtai][txtai] only when the log shows frequent misses caused by different wording rather than missing content.

## What a spike found

In a spike on this radar's 441 articles, 36 queries were written to share few words with their target:

- Keyword search placed the right article in the top three for 25 queries and in the top ten for 28.
- txtai's hybrid mode, which blends keyword and meaning scores ([equal weights by default][txtaiquery]), also scored 25 in the top three but 32 in the top ten, and found two articles that keyword search missed entirely.
- Names with hyphens or dots, such as okf-agent-memory and lat.md, ranked first in both.
- The keyword install was 206 MB and indexed in about 0.13 seconds. The txtai install was 998 MB and indexing took about 26 seconds. On macOS, the first txtai run crashed in torch's Apple-GPU code and needed the GPU disabled.

The assistant wrote the queries after reading the article descriptions, so the test is not blind. No PDF, DOCX or sensitive data was tested.

## Logging misses

Keyword search does not flag its own misses. Misses averaged a top score of 5.65 against 7.53 for hits, but all 11 misses scored above the lowest hit, so no score cutoff catches them. The gap between first and second place was smaller for misses (0.61 against 2.13), which is a hint, not a tested rule. Logging therefore needs a person's judgment.

## Constraints

- The bm25s file loader and command line read plain text, CSV, JSON and JSONL, so PDF and DOCX need a separate extraction step.
- txtai reads PDF and Office files through a backend; with none installed, its [Textractor][textractor] pipeline assumes the input is HTML.
- bm25s has open reports of concurrent corpus reads returning the wrong document ([#203][i203]) and a crash in `get_scores` on stopword-only queries ([#214][i214]). Neither reproduced in the spike with 8 threads over 280 queries; a stopword-only query returned an arbitrary zero-score article.

## Radar Assessment

Measure Before You Vectorize sits in Techniques, Assess, inner. It turns the choice between keyword and vector search into a measured decision, and the spike supports a keyword-first start on a small public corpus. It stays in Assess because the evidence comes from a first-person experiment on public data, not from use in a production pipeline.

## References

[bm25s]: https://github.com/xhluca/bm25s
[txtai]: https://github.com/neuml/txtai
[txtaiquery]: https://github.com/neuml/txtai/blob/HEAD/docs/embeddings/query.md
[textractor]: https://github.com/neuml/txtai/blob/HEAD/docs/pipeline/data/textractor.md
[i203]: https://github.com/xhluca/bm25s/issues/203
[i214]: https://github.com/xhluca/bm25s/issues/214
