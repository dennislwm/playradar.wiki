---
title: pydoll
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
created: 2026-05-26
last_updated: 2026-05-26
tags: [browser-automation, scraping, python, chromium, cdp]
source_url: https://github.com/autoscrape-labs/pydoll
---

# pydoll

A Python library for automating Chromium-based browsers via the Chrome DevTools Protocol (CDP) without WebDriver. Provides realistic browser interactions that are indistinguishable from a human user, bypassing bot-detection mechanisms that target WebDriver-based tools.

## How It Differs from Alternatives

Standard browser automation tools (Selenium, Playwright) communicate with the browser via WebDriver — a well-known protocol that anti-bot systems fingerprint and block. Pydoll connects directly to Chromium via CDP, the same protocol used by browser developer tools, eliminating the WebDriver detection surface.

The API surface is similar to Playwright: navigate to a URL, click elements, fill forms, extract content, wait for conditions. No Node.js dependency — pure Python async implementation.

## Relationship to Other Radar Entries

Three tools on the radar address browser interaction:

- **browser-use**: LLM-agent-driven web automation; the model decides what to click.
- **Firecrawl**: Managed scraping API for structured data extraction at scale.
- **pydoll**: Scripted, non-LLM automation for sites that block WebDriver; the developer writes the interaction logic explicitly.

Pydoll is the right choice when: the target site actively blocks Selenium/Playwright, LLM-driven automation is overkill, and a scripted workflow is sufficient.

## Radar Assessment

Placed in **Tools / Assess / inner**. CDP-native approach fills a genuine gap for scripted automation against bot-detection-enabled sites. Inner position reflects pure Python install, async-native design, and direct applicability to scraping and automation workflows where WebDriver detection is a blocker. Trial gate: one automation workflow against a site that blocks Playwright/Selenium, completed successfully with pydoll and verified across at least five runs.
