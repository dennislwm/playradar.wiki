---
title: LEANN
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# LEANN

Vector databases store every embedding, so private retrieval-augmented generation over personal data consumes a lot of disk. [LEANN][repo] indexes personal data locally while using far less storage.

## How it works

- It stores a pruned graph and recomputes embeddings only for the nodes a search visits, keeping well-connected hub nodes.
- The README claims 60 million text chunks fit in 6 GB instead of 201 GB, and reports 91 to 97 percent savings across its benchmarks. These are the project's own figures, described in an [arXiv paper][paper].
- A Python API (`LeannBuilder`, `LeannSearcher`, `LeannChat`), a command-line tool (`build`, `search`, `ask`, `watch`) and an MCP server for Claude Code are provided.
- Sources include files (PDF, DOCX, code), Apple Mail, Chrome history, iMessage, ChatGPT and Claude exports, and live data through MCP servers.
- OpenAI is the default model host. Any OpenAI-compatible server works, including Ollama, LM Studio and vLLM.

## Maturity

The project is MIT licensed, was [created on 2025-06-09][api], has about 13.7k stars and 44 open issues, and states that it won an MLsys 2026 Best Paper award. The DiskANN backend has platform-specific build requirements, and the email and iMessage examples are macOS-only.

## Radar Assessment

LEANN sits in Assess, inner position. Adoption is strong and the storage trade-off is clear, but it overlaps DuckDB Vector Search and other retrieval blips already on the radar. There is no first-person use and the benchmarks come from the authors, so it is worth exploring rather than trialling.

## References

[repo]: https://github.com/StarTrail-org/LEANN
[paper]: https://arxiv.org/abs/2506.08276
[api]: https://api.github.com/repos/StarTrail-org/LEANN
