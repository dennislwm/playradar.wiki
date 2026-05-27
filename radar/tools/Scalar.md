---
title: Scalar
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
created: 2026-05-22
last_updated: 2026-05-22
related: ["[[Bruno]]", "[[APISpecQuickstart]]"]
---

# Scalar

Scalar is a fully open-source API developer platform built around the OpenAPI standard. It combines API reference documentation, an API registry, an API client, and SDK generation into a single ecosystem, addressing the full lifecycle from spec authoring to client delivery.

## Products

**API Docs** generates modern, readable API reference documentation from OpenAPI specs. Supports Markdown and MDX for prose sections, custom HTML/CSS/JS, GitHub sync for spec updates, and fine-grained access controls. Positioned as a more capable and visually modern alternative to Swagger UI and Redoc.

**API Registry** provides centralized storage and versioning for OpenAPI documents, JSON schemas, and Spectral linting rules, with Git integration. Addresses the "where does the spec live and who owns it" problem in multi-team API environments.

**API Client** is an offline-first, open-source API testing tool — a direct Postman alternative. Local sync, no account required for basic use. Overlaps with Bruno (already on the radar at Trial inner); Scalar's client is tightly integrated with its docs platform, while Bruno is standalone and Git-native.

**SDK Generation** automatically produces type-safe client libraries in TypeScript, Python, Go, PHP, Java, and Ruby from an OpenAPI spec.

## Positioning vs Bruno

Bruno and Scalar address adjacent but distinct needs. Bruno is optimized for API testing in Git-native workflows (collections as files, CI runner). Scalar is optimized for the documentation and SDK delivery side of API development. The two are complementary: Bruno for iterative testing during development, Scalar for publishing reference docs and generated SDKs to consumers.

## Radar Assessment

Scalar sits at Tools → Assess inner. The combination of docs, registry, client, and SDK generation in one open-source OpenAPI-native tool is a broader offering than any single-purpose alternative. Inner position reflects direct applicability to any team publishing an API to external or internal consumers. The trial gate is API docs published from a real OpenAPI spec with at least one generated SDK validated against a live endpoint.
