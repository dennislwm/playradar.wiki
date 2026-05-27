---
title: Decap CMS
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
created: 2026-05-22
last_updated: 2026-05-22
related: ["[[CloudflarePages]]", "[[CloudflareWorkers]]"]
---

# Decap CMS

Decap CMS (formerly Netlify CMS) is an open-source, Git-backed headless CMS that adds a browser-based editorial interface to static site repositories. Content edits are committed directly to the Git repository; CI/CD pipelines rebuild and deploy the site on each commit. No database or persistent server is required beyond a small OAuth proxy.

## Architecture

Decap CMS is a single-page React application served as a static asset alongside the site. Editors log in via a Git provider (GitHub, GitLab, Bitbucket); the CMS writes changes as Git commits through the provider's API. An OAuth proxy — deployable on Cloudflare Workers or any small server — handles the authentication handshake.

## Key Capabilities

- Works with any static site generator: Hugo, Jekyll, Astro, Next.js, Eleventy
- Editorial workflow: draft → review → publish via Git branches and pull requests
- Form-based UI for structured content types defined in a YAML config file
- Media management with support for Git LFS or external asset backends
- Self-hostable with no vendor lock-in; MIT licensed

## Radar Assessment

Decap CMS sits at Tools → Assess center. It directly complements Cloudflare Pages and Cloudflare Workers already on the radar — the three tools form a complete free-tier JAMstack publishing stack with no infrastructure cost. Center position reflects a conditional use case: the tool adds meaningful value only when non-technical editors need to contribute content without direct Git access. For solo technical projects, direct Git commits are simpler. The remaining gate before moving inner is a completed deployment where a non-technical editor successfully publishes content through the CMS interface.
