---
title: Helm plus Kustomize Layered Config
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
created: 2026-12-12
last_updated: 2026-12-12
tags: [kubernetes, helm, kustomize, configuration]
source_url: https://offbyone.ink/posts/helm-vs-kustomize
---

# Helm plus Kustomize Layered Config

Teams that deploy to Kubernetes must decide how to package and vary configuration. Template-driven packages and patch-driven overlays solve different problems, and teams that pick only one tend to fight it. A [blog post comparing Helm and Kustomize][post] argues that most mature teams use both, each where it fits.

## What the Technique Is

Helm is used for third-party software. Chart versions are pinned, and Helm provides versioned releases and rollback. Kustomize is used for the team's own application across environments, because it patches plain YAML, produces readable diffs and is built into kubectl.

When a chart lacks a field the team needs, the post recommends rendering the chart with `helm template` and patching the output with Kustomize, instead of forking the chart. Config changes that should restart pods use Kustomize's configMapGenerator. Secrets stay out of values files.

## Outcomes

- Vendor charts stay upgradable because they are never forked.
- Per-environment differences remain reviewable as small diffs.
- Third-party installs keep rollback.

## Caveats

The post reports behavior changes in Helm 4: `--atomic` is replaced by `--rollback-on-failure`, and `helm version -c` causes Kustomize's `--enable-helm` to fail. It advises testing pipelines before upgrading. All examples were tested by the author on Helm 4.3 and kubectl 1.35.

## Radar Assessment

Assess, center. The pattern is described in a single blog post and was tested by its author on one tool version pair. There is no first-person production use in this wiki, so the ring is Assess. The guidance is mainstream, which places it near the middle of the ring.

## References

[post]: https://offbyone.ink/posts/helm-vs-kustomize
