---
title: Floci
type: tool
created: 2026-05-19
last_updated: 2026-05-19
related: ["[[Playradar]]", "[[radar/techniques/LambdaUnitTesting]]"]
sources: ["https://floci.io/"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# Floci

An open-source AWS emulator built with Quarkus Native that provides local AWS development and testing without cost, auth tokens, or restrictions. Wire-compatible with LocalStack on port 4566.

## Context

LocalStack began requiring a paid auth token in March 2026, removing unrestricted free local AWS emulation from the market. Floci was built to fill that gap under a permissive MIT licence with no sign-up, no telemetry, and no feature gating.

## Performance

| Metric | Floci | LocalStack |
|---|---|---|
| Startup time | 24 ms | ~3,300 ms |
| Idle memory | 13 MiB | 143 MiB |
| Docker image size | ~90 MB | ~1 GB |
| Lambda throughput | 289 req/s | 120 req/s |

The 138x startup advantage is significant for CI/CD pipelines where emulator cold starts add to pipeline duration.

## Capabilities

45 AWS services including S3, Lambda, DynamoDB, RDS, ECS, EKS, ElastiCache, API Gateway v2, Route53, and Auto Scaling. SDK compatibility: 1,925 of 1,925 tests passing. Full IAM authentication and SigV4 validation.

Floci runs real service engines rather than mocking responses. Lambda functions execute in isolated Docker containers. RDS provides actual PostgreSQL or MySQL instances. Redis runs as a real container with IAM proxy authentication.

## Migration from LocalStack

Floci is wire-compatible: same port (4566), same credentials format. Switching requires changing no application code — only the Docker image reference. Services unavailable in LocalStack Community Edition (ElastiCache, RDS, API Gateway v2, Route53, Auto Scaling) are included in Floci.

## Multi-Tenancy

Supports per-account isolation on a single instance, enabling multiple test environments or parallel CI runs on one machine.

## Radar Assessment

Floci sits in the **Assess** ring of the **Tools** quadrant, at inner position. First studied via floci.io on 2026-05-19; no personal use of Floci specifically, though LocalStack was used previously. The LocalStack auth-token requirement (March 2026) makes Floci the natural free replacement. Inner position reflects a near-zero migration cost from LocalStack (wire-compatible, same port and credentials), MIT licence with no restrictions, and direct applicability to any existing AWS local development setup. The remaining gate before Trial is a completed substitution on an active project.
