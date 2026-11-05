---
title: Bottleneck-Driven Async Crawler Scaling
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
created: 2026-11-05
last_updated: 2026-11-05
tags: [crawling, asyncio, performance, scraping]
source_url: https://blog.lyc8503.net/en/post/high-performance-crawler/
---

# Bottleneck-Driven Async Crawler Scaling

Bottleneck-Driven Async Crawler Scaling is a way of making a data-collection job much faster by finding the single slowest layer, fixing it, and repeating. It is documented in a [practitioner write-up of taking a crawler from about 1 to 10,000 requests per second][post].

## The Problem It Solves

A simple one-request-at-a-time crawler is far too slow for large jobs. The write-up starts from a serial crawler running at about 5.8 requests per second against a target of one billion IDs, which would take tens of thousands of hours. Adding more threads did not help and wasted CPU on switching between them. The business outcome is that a collection job that was infeasible becomes a matter of hours, without buying more machines.

## The Pattern

The pattern is to measure, find the limiting layer, fix only that layer, and measure again. In the source, the sequence was:

1. Replace threads with asynchronous I/O and a bounded sliding window of in-flight tasks, so a new task starts as each one finishes.
2. Share one HTTP session across requests. Creating a session per request exhausted the connection-tracking table on the author's router and stalled throughput. Pooling connections removed the stall.
3. Split the input range across several processes once a single process is limited by CPU. The author reports about 10,000 requests per second with ten processes.
4. Watch system metrics such as connection-tracking usage, CPU and bandwidth to see which layer is the next limit.

## Constraints

The source also rotates the outgoing IPv6 address to avoid a per-address rate limit. That step depends on how the target applies limits and is not part of the reusable pattern. The author chose to cap the rate far below the measured peak out of courtesy to the target, and notes that aggressive scraping leads operators to tighten anti-scraping rules. The post is published under a CC BY-NC-SA license.

## Relationship to Other Radar Entries

The technique applies to jobs built with [[Scrapy]] or [[Crawlee for Python]], and pairs with [[Data Contracts for Scraping Pipelines]], which validates what the faster crawler collects.

## Radar Assessment

The technique is placed in Techniques / Assess / center. It generalises well beyond the one case: bounded concurrency, connection pooling, and process sharding are widely applicable. The evidence is a single third-party write-up, and no first-person use has been confirmed, so the ring is Assess. Moving to Trial requires applying it once in the user's own collection pipeline.

## References

[post]: https://blog.lyc8503.net/en/post/high-performance-crawler/
