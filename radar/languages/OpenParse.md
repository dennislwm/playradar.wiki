---
title: open-parse
radar_quadrant: Languages & Frameworks
radar_ring: Assess
radar_position: inner
created: 2026-05-22
last_updated: 2026-05-22
related: ["[[Scrapy]]", "[[DataContractsScraping]]"]
---

# open-parse

open-parse is a Python library for layout-aware PDF chunking designed for use in LLM retrieval-augmented generation (RAG) pipelines. It parses PDF documents by analyzing visual layout rather than treating the document as a flat text stream, grouping related content the way a human reader would.

## Problem

Standard PDF text extraction tools (PyMuPDF, pdfplumber) extract raw text without preserving semantic structure. Naive text splitting for RAG — splitting by character count or sentence boundary — produces chunks that split tables mid-row, separate headings from their content, and break multi-column layouts. The result is degraded retrieval quality and hallucination-prone LLM responses.

## Approach

open-parse analyzes the visual bounding boxes of text elements to reconstruct document structure. Tables are extracted into clean Markdown. Headings are associated with their following paragraphs. Multi-column layouts are linearized correctly. An optional ML mode adds UniTable-based table detection for higher accuracy on complex tables.

## Installation

```bash
pip install openparse
# Optional ML table detection:
pip install "openparse[ml]"
openparse-download
```

## Basic Usage

```python
import openparse

parser = openparse.DocumentParser()
parsed_doc = parser.parse("document.pdf")

for node in parsed_doc.nodes:
    print(node.text)
```

The architecture is extensible — custom post-processing steps can be added to filter, merge, or re-chunk nodes after initial parsing. Semantic clustering via embeddings is also supported for grouping topically related nodes across page boundaries.

## Radar Assessment

open-parse sits at Languages & Frameworks → Assess inner. Layout-aware chunking is a well-known gap in document RAG pipelines; naive text splitting is the most common source of poor retrieval quality in PDF-heavy use cases. open-parse is open-source and addresses this without the $10/1,000-page cost of commercial alternatives. Inner position reflects direct applicability to any RAG pipeline that ingests PDFs. The trial gate is integration into a working pipeline with verified chunk quality improvement over naive text splitting.
