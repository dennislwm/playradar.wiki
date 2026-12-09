---
title: weavon
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# weavon

Teams that convert documents between formats such as Markdown, Word, EPUB and PDF usually depend on Pandoc, which needs a separate TeX install to produce PDFs. weavon is a single program written in Rust that aims to replace Pandoc as a drop-in, with a PDF engine built in.

## What It Does

The project reads 56 formats and writes 83, [per its README][readme]. It supports Lua and JSON filters, citation processing, a WebAssembly build, a chunker that splits documents for retrieval-augmented generation, a diff that outputs Word tracked changes, and LSP and MCP servers.

## Limits

The built-in PDF engine covers only a subset of LaTeX. Default Office, EPUB and citation styles differ from Pandoc's. The parity figure (99.93% of Pandoc's test baseline) and the speed figure (53x on a macOS runner) are self-reported. The project states that it was built with heavy use of AI coding tools.

## Maturity Signals

The repository was [created on 2026-11-09][api] under Apache-2.0. At review it had 942 stars and 20 open issues, with version 0.3.0 released on 2026-12-07. No adopters are named.

## Related

[[Markitdown]], [[docling]] and [[Marker]] are other tools that convert documents into text.

## Radar Assessment

weavon is placed in Assess within Tools, at the outer edge. It addresses a real dependency problem, but the project is under a month old, its benchmarks are self-reported, and there is no confirmed first-person use.

## References

[readme]: https://github.com/weavon/weavon
[api]: https://api.github.com/repos/weavon/weavon
