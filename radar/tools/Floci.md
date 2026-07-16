---
title: Floci
type: tool
created: 2026-05-19
last_updated: 2026-07-11
related: ["[[Playradar]]", "[[radar/techniques/LambdaUnitTesting]]", "[[radar/platforms/AWSVPCLattice]]"]
sources: ["https://floci.io/", "https://github.com/floci-io/floci"]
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

68 AWS services as of 2026-07-11 (up from 45 at first study), spanning core app services (S3, SQS, SNS, DynamoDB, Lambda, IAM, KMS, Secrets Manager, SSM), events and workflows (EventBridge, Step Functions, CloudWatch), API and identity (API Gateway REST and v2, AppSync, Cognito, ACM, Route53, Cloud Map), containers and compute (ECS, EC2, EKS, ECR, Auto Scaling, Elastic Beanstalk, ELB v2), data and analytics (Athena, Glue, EMR, OpenSearch, Bedrock Runtime), databases (RDS, Neptune, DocumentDB, ElastiCache), messaging (SES, Kinesis, MSK), and security/governance (WAF v2, CloudTrail, CloudFront). SDK compatibility: 1,925 of 1,925 tests passing. Full IAM authentication and SigV4 validation.

Floci runs real service engines rather than mocking responses. Lambda functions execute in isolated Docker containers. RDS provides actual PostgreSQL or MySQL instances. Redis runs as a real container with IAM proxy authentication.

Floci does not emulate AWS VPC Lattice (see [[radar/platforms/AWSVPCLattice]]). Its networking coverage stops at Route53, Cloud Map, ELB v2, CloudFront, and API Gateway — VPC-level constructs (VPC Lattice, Transit Gateway, PrivateLink) are outside its current scope, which focuses on compute, data, and application services rather than the VPC networking layer. Confirmed by searching the [floci-io/floci][gh] repository README and source for any "lattice" reference (none found, checked 2026-07-11).

## Migration from LocalStack

Floci is wire-compatible: same port (4566), same credentials format. Switching requires changing no application code — only the Docker image reference. Services unavailable in LocalStack Community Edition (ElastiCache, RDS, API Gateway v2, Route53, Auto Scaling) are included in Floci.

## Multi-Tenancy

Supports per-account isolation on a single instance, enabling multiple test environments or parallel CI runs on one machine.

## Companion Tooling

[floci-dash][floci-dash], a separate open-source project by ofsazib (26 stars, MIT licensed, actively maintained as of 2026-07-08), adds an AWS-Console-style web dashboard on top of Floci — browsing and managing S3 buckets, DynamoDB tables, Lambda functions, and other emulated services visually rather than through the AWS CLI or SDK. It runs alongside Floci (React + Hono + Docker) and does not change Floci's core emulation scope or ring placement.

## Radar Assessment

Floci sits in the **Assess** ring of the **Tools** quadrant, at inner position. First studied via floci.io on 2026-05-19; no personal use of Floci specifically, though LocalStack was used previously. The LocalStack auth-token requirement (March 2026) makes Floci the natural free replacement. Inner position reflects a near-zero migration cost from LocalStack (wire-compatible, same port and credentials), MIT licence with no restrictions, and direct applicability to any existing AWS local development setup. The remaining gate before Trial is a completed substitution on an active project. Service coverage has grown from 45 to 68 since first study, though VPC-level networking constructs such as VPC Lattice remain out of scope.

## References

[gh]: https://github.com/floci-io/floci
[floci-dash]: https://github.com/ofsazib/floci-dash
