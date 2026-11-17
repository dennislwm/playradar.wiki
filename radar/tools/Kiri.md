---
title: kiri
type: tool
created: 2026-11-17
last_updated: 2026-11-17
related: ["[[OrbStack]]", "[[Apple Native Containers]]", "[[Docker Sandboxes]]"]
sources: ["https://github.com/libracoder/kiri"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# kiri

Running containers on a laptop usually means a heavy desktop app and a slow start. [kiri][repo] is a container runtime written in Rust for macOS, Windows (through WSL 2) and Linux. It runs containers in one small Linux VM and speaks the Docker Engine API, so the `docker` command, Compose and buildx work against it unchanged.

The README lists local `*.kiri.local` addresses with HTTPS, a one-command single-node Kubernetes cluster, Linux machines, a native window with a menu bar item, and an import command for OrbStack and Docker Desktop. It reports a median container start of 2.55 ms through the Docker API, against 213 ms for Docker Desktop and 380 ms for OrbStack, with the method in a `bench/results.json` file in the repository. These figures are self-published.

## Radar Assessment

kiri is placed in **Assess** at the center position. The repository is Apache-2.0 licensed, was created on 2026-11-02, and had about 8,900 stars and 156 open issues and pull requests when checked on 2026-11-17, with release v0.2.1 on 2026-11-15. It is young, moves fast, and its benchmark is unverified by third parties. There is no first-person use, so the ring is Assess.

## References

[repo]: https://github.com/libracoder/kiri "libracoder/kiri on GitHub"

- [repo]
