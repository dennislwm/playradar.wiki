---
title: OpenTelemetry Git Performance
type: technique
created: 2026-05-21
last_updated: 2026-05-21
related: ["[[radar/techniques/ServiceLevelObjectives]]"]
sources: ["https://github.blog/2023-10-16-measuring-git-performance-with-opentelemetry/"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# OpenTelemetry Git Performance

A technique for instrumenting Git operations with OpenTelemetry traces and metrics to measure developer-facing performance, identify regressions in VCS operations, and establish SLOs for repository health.

## GitHub's Implementation

GitHub engineering applied OpenTelemetry to measure Git clone, fetch, and push latencies across their infrastructure. Key findings from the 2023 article:

- Git natively supports a `GIT_TRACE2` event log format. GitHub built an exporter that translates `GIT_TRACE2` events into OpenTelemetry spans.
- This produces distributed traces for Git operations: each clone or fetch becomes a trace with child spans for pack negotiation, object transfer, and index rebuilding.
- Traces are routed into their existing observability stack (Jaeger-compatible backends) without a separate toolchain.

## Why VCS Observability Matters

Slow Git operations are a leading cause of developer productivity loss in large repositories. Without instrumentation, degradations are reported anecdotally ("clones feel slow") rather than detected proactively. Applying OpenTelemetry to Git converts subjective developer experience into a measurable signal suitable for alerting and SLO definition.

## Applicability

The technique applies to any organisation running self-hosted Git infrastructure or managing monorepos where clone/fetch times are measurable pain points. For hosted platforms (GitHub.com, GitLab.com) it is less actionable — users do not control server-side instrumentation.

For developer tooling more broadly, the same pattern extends to: CI/CD pipeline steps, build system invocations, and test runner execution — any developer-facing process where latency degrades productivity but remains unmeasured.

## Radar Assessment

OpenTelemetry Git Performance sits in the **Assess** ring of the **Techniques** quadrant, at center position. First studied via the GitHub Engineering Blog (2023-10-16). The OpenTelemetry standard is mature and in wide use for service observability; applying it to developer tooling is an emerging extension. That is third-party study, not first-person use: the technique has not been implemented here, and the Trial ring requires that, so it stays at Assess. Center position reflects that it applies only to self-hosted Git infrastructure or a monorepo with measurable VCS performance problems, and is irrelevant on small repositories or fully-hosted platforms. The gate to Trial is a first-person `GIT_TRACE2`-to-OTel implementation feeding an observability backend.
