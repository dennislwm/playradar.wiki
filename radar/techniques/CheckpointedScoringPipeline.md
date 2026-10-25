---
title: Checkpointed Scoring Pipeline
type: technique
created: 2026-10-25
last_updated: 2026-10-25
related: ["[[Temporal]]", "[[Deterministic-Tool / Agent-Reasoning Partition]]", "[[Playradar]]"]
sources: ["https://aws.amazon.com/blogs/compute/building-an-aeo-scoring-pipeline-with-aws-lambda-durable-functions/"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Checkpointed Scoring Pipeline

A Checkpointed Scoring Pipeline audits content in independently saved stages: a repeatable numeric score first, a language model analysis second, then reports and a trend record. If a stage fails, the run resumes from that stage instead of starting over.

## The Problem It Addresses

Content that AI agents cannot parse well may be left out of AI-generated answers regardless of search ranking, so teams want a way to measure how agent-friendly their pages are. A naive audit script that calls a paid language model on every run wastes money whenever a late step fails and the whole job restarts.

## The Pattern

The [AWS Compute Blog example][aws-blog] runs a five-step audit:

1. Fetch a page.
2. Score it against five signals (discoverability, parsability, token efficiency, capability signaling and access control) on a deterministic 0 to 100 scale.
3. Analyze the results with a language model.
4. Publish HTML and JSON reports.
5. Record the scores for trend tracking.

An optional human approval gate can sit between steps. Each stage is a checkpointed step, so a retry resumes from the failed step without repeating earlier work or paid inference.

## Worked Example

The AWS version uses Lambda durable functions with Amazon Bedrock, Amazon S3, Amazon DynamoDB and AWS SAM. The function suspends between steps without incurring compute cost. The same shape applies to any durable execution engine, such as Temporal.

## Limits

Scoring uses a plain HTTP GET, so pages rendered by JavaScript may score lower. The article does not state general availability status for the durable functions feature, and its prerequisites include Bedrock model access, SAM CLI v1.100 or later and Python 3.12 or later.

## Radar Assessment

The Checkpointed Scoring Pipeline sits in the **Assess** ring of the **Techniques** quadrant, at inner position. It is a concrete, transferable pattern that separates deterministic scoring from paid analysis, which matches the existing Deterministic-Tool / Agent-Reasoning Partition blip. No first-person production use exists, so the ring is Assess, and the source documents one vendor's implementation only.

## References

[aws-blog]: https://aws.amazon.com/blogs/compute/building-an-aeo-scoring-pipeline-with-aws-lambda-durable-functions/
