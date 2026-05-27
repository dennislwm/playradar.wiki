---
title: Cloudflare Workers
radar_quadrant: Platforms
radar_ring: Assess
radar_position: inner
created: 2026-05-22
last_updated: 2026-05-22
related: ["[[CloudflarePages]]", "[[CloudflareEmailRouting]]", "[[Counterscale]]"]
---

# Cloudflare Workers

Cloudflare Workers is a serverless edge compute platform that executes JavaScript, TypeScript, or Python functions at Cloudflare's global network edge, close to end users rather than in a single cloud region. Functions are invoked per HTTP request and handle routing, transformation, or full application logic.

## Capabilities

Workers run on the V8 isolate model — cold starts are sub-millisecond compared to container-based serverless. Persistence options include D1 (SQLite-backed relational storage), KV (eventually consistent key-value), R2 (object storage), and Durable Objects (strongly consistent coordination).

Local development uses the Wrangler CLI, which emulates the Workers runtime and supports hot reload. Deployment is a single command.

The free tier covers 100,000 requests per day with no expiry. Workers are deployed globally with no region selection required.

## Python Support (April 2024)

Cloudflare added Python support via Pyodide — CPython compiled to WebAssembly — running inside the same V8 isolate. Pure Python packages from PyPI are available; packages with C extensions (numpy, pandas, cryptography) require a WASM build and are not reliably usable. All Workers bindings (KV, R2, D1, Durable Objects) are accessible from Python. This makes Workers accessible to Python-first teams for webhook receivers, API proxies, and data transformation handlers without requiring JavaScript.

## Positioning vs Cloudflare Pages

Cloudflare Pages handles static site hosting with CDN delivery. Workers handle dynamic request logic: API proxies, edge authentication, A/B routing, request rewriting, and full CRUD applications via D1. The two are complementary — Pages can invoke Workers for dynamic routes.

## Radar Assessment

Cloudflare Workers sits at Platforms → Assess inner. The platform is mature, broadly adopted, and free to trial. Inner position reflects a clear, low-friction trial path (Wrangler CLI plus a Cloudflare account) and strong complementarity with Cloudflare Pages and Cloudflare Email Routing already on the radar. Workers extend the Cloudflare stack from static hosting into dynamic serverless compute without introducing a new vendor. The remaining gate before Trial is a completed deployment handling at least one production or personal project request.
