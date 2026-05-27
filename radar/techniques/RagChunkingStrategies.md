---
title: RAG Chunking Strategies
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# RAG Chunking Strategies

RAG chunking strategies are the methods used to divide source documents into segments before embedding them into a vector store for retrieval-augmented generation (RAG) pipelines. How a document is split determines the specificity and relevance of retrieved context, directly affecting LLM response quality. The topic was surveyed in a June 2024 Stack Overflow blog article drawing on commentary from Pinecone's developer advocacy team.

The core tension is between chunk size and semantic fidelity. A chunk that is too large produces a vector that is too diffuse to match narrow queries precisely. A chunk that is too small loses surrounding context, reducing the LLM's ability to generate a coherent response.

## Chunking Strategies

**Fixed-size chunking** splits text at a fixed token or character boundary regardless of content. It is the cheapest approach computationally and works adequately for homogeneous datasets such as news articles or blog posts where documents follow a consistent structure.

**Variable-size chunking** applies different sizes across a mixed document corpus. It accommodates heterogeneous content — code, prose, and tabular data in the same index — but requires heuristics or configuration per document type.

**Recursive / semantic splitting** divides text at natural boundaries (paragraphs, sentences, headings) rather than fixed counts. It preserves the logical structure of the source and tends to produce higher retrieval precision for prose-heavy documents.

**Metadata-augmented chunks** attach structured metadata — source URL, document section, category tags — to each chunk alongside the embedding. The metadata enables pre-filtering that reduces the vector search space before similarity scoring, and provides citation links for grounding LLM responses.

## Radar Assessment

Placed in **Techniques / Assess / inner**.

RAG chunking is a non-obvious first-class engineering decision that teams frequently collapse into a default (fixed-size splits) without evaluating the tradeoff. The similarity score between a query vector and a chunk vector degrades when the two differ substantially in scope — embedding a full chapter against a sentence-length query produces low specificity. Teams building RAG pipelines should evaluate chunking strategy explicitly rather than accepting framework defaults.

The technique is in active industry evolution: semantic and recursive splitting libraries (LangChain's `RecursiveCharacterTextSplitter`, LlamaIndex's node parsers) are maturing, and metadata-augmented retrieval is becoming standard practice. Inner position reflects direct applicability to any team building on top of a vector store.

Trial gate: a RAG pipeline where chunking strategy was explicitly evaluated against at least two approaches (e.g. fixed-size vs. recursive semantic), with retrieval precision measured on a representative query set.
