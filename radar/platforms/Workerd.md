---
title: workerd
type: platform
created: 2026-12-07
last_updated: 2026-12-07
related: []
sources: ["https://github.com/cloudflare/workerd"]
radar_quadrant: Platforms
radar_ring: Assess
radar_position: center
---

# workerd

Durable Objects, small named servers that each own one piece of state, normally run only on Cloudflare's network. Teams that want the same model on their own infrastructure need a runtime they can host.

## What It Is

[workerd][repo] is the open-source JavaScript and WebAssembly runtime behind Cloudflare Workers. It self-hosts Workers and Durable Objects, powers Wrangler local development and can run as a programmable HTTP proxy. A project starts with `npx workerd serve` or a Docker image, and state is stored on local disk by default.

## Clustering

An experimental mode runs several processes against a shared S3 or GCS bucket. Each object has one leader at a time. When a leader stops or loses its lease, another instance takes over from the bucket, with no external consensus service. A [Kubernetes sample][sample] runs three pods with an in-cluster S3 emulator and is documented as having no redundancy.

## Requirements and Limits

The README states that workerd is not a hardened sandbox, so possibly malicious code should run inside a VM or another sandbox. Clustering needs the experimental flag, and its protocol can change between versions. One cluster is one trust domain, peer traffic is unencrypted, and peer addresses must be private. Many services, including KV, Queues, D1 and R2, are experimental, and others such as Workers AI are not supported.

## Repository Signals

As of 2026-12-07 the repository has about 9.7k stars and 379 open issues. It was created on 2022-09-15 and is licensed under Apache-2.0.

## Radar Assessment

workerd is placed in **Assess** at the center position. It is a mature, actively maintained runtime backed by Cloudflare. Self-hosted clustering is still experimental, and there is no first-person use.

## References

[repo]: https://github.com/cloudflare/workerd "cloudflare/workerd repository"
[sample]: https://github.com/cloudflare/workerd/blob/main/samples/kubernetes/README.md "workerd Kubernetes sample"
