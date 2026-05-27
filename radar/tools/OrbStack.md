---
title: OrbStack
type: tool
created: 2026-05-26
last_updated: 2026-05-26
related: ["[[radar/techniques/DockerSecuritySelfHosting]]", "[[radar/tools/SlimToolkit]]", "[[radar/tools/Skopeo]]"]
sources: ["https://orbstack.dev/download"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# OrbStack

Fast, lightweight Docker Desktop replacement for macOS using Apple's native Virtualization Framework. Drop-in compatible with the Docker CLI and Docker Compose; significantly faster startup and lower memory than Docker Desktop.

## What It Provides

OrbStack replaces the Docker Desktop VM layer on macOS with a runtime built on Apple's Hypervisor.framework. The same `docker`, `docker compose`, and Docker socket work unchanged — no migration steps required.

Performance characteristics vs Docker Desktop:

| | OrbStack | Docker Desktop |
|---|---|---|
| Container startup | ~1-2 seconds | 60+ seconds (cold VM) |
| Idle memory | ~100 MB | 1-2 GB |
| Volume mount speed | Near-native | Slow (osxfs bottleneck) |
| CPU at idle | Minimal | Persistent background usage |

The volume mount speed improvement is the most practically significant: hot-reload dev workflows (Node.js, Python, Go) that watch filesystem changes run at near-native speed rather than through the osxfs bridge.

Additional capabilities:
- **Linux VMs** — spin up Ubuntu, Fedora, Arch, or custom Linux VMs alongside containers from the same app, with SSH access and shared networking
- **Rosetta support** — transparent x86_64 emulation on Apple Silicon for images without ARM variants
- **OrbStack CLI** — `orb` command for VM management alongside the standard `docker` CLI

## Licensing

OrbStack is free for personal use; a commercial licence is required for business use. The application is macOS-only and closed-source; the underlying Docker engine remains open-source.

## Radar Assessment

OrbStack sits in the **Assess** ring of the **Tools** quadrant, at inner position. First studied via orbstack.dev (2024-09-02). The performance gap over Docker Desktop is large enough to affect developer productivity in any project with multi-service Docker Compose stacks or filesystem-heavy volume mounts. Drop-in compatibility makes adoption zero-friction for any macOS developer currently using Docker Desktop. Inner position reflects immediate applicability and free personal tier. Remaining gate before Trial is adoption as the primary Docker runtime on an active development machine for one month with no regressions observed.
