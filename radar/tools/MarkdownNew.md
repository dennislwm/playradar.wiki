---
title: markdown.new
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# markdown.new

markdown.new is a Cloudflare-powered URL-to-Markdown conversion service. Navigating to `markdown.new/https://any-url.com` returns clean Markdown extracted from that page using Cloudflare's Browser Rendering API, which handles JavaScript-heavy pages. No API key, sign-up, or self-hosting is required.

## Radar Assessment

Extracting readable content from web pages for AI pipelines typically requires either a self-hosted scraping service or a paid API. markdown.new provides zero-friction single-URL extraction: paste a URL pattern into a browser or script and receive Markdown back immediately.

Placed in Assess at outer position because Firecrawl covers the URL-to-Markdown category on this radar with greater capability — site-scale crawling, structured JSON extraction, and MCP integration. markdown.new occupies the simpler end of the same spectrum: no setup, no API key, one URL at a time. The outer position reflects that it is a convenience tool for quick one-off extractions rather than a production pipeline component; teams needing reliable, scalable extraction should use Firecrawl. Worth knowing as a zero-cost fallback for single-page extraction in scripts and agent workflows.
