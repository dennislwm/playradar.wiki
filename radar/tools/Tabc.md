---
title: tabc
type: tool
created: 2026-11-28
last_updated: 2026-11-28
related: ["[[OrbStack]]", "[[AppleNativeContainers]]"]
sources: ["https://github.com/fzakaria/tabc"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# tabc

Linux containers normally need a Linux kernel. On a Mac or Windows that means running a virtual machine in the background.

## What It Is

[tabc][repo] is an OCI container runtime, used in place of runc with Docker or Podman, that runs each container inside a headless Chromium tab. The tab boots a Linux kernel compiled to WebAssembly that runs aarch64 programs. Image files are served on demand, and input, output and network traffic pass over a WebSocket. Release archives exist for Linux, macOS and Windows.

## Requirements and Limits

The WebAssembly kernel it depends on is licensed under GPL-2.0. The project has one maintainer and no published releases.

## Repository Signals

As of 2026-11-28 the repository has 108 stars and no open issues. It was created on 2026-11-25 and is licensed under MIT.

## Radar Assessment

tabc is placed in **Assess** at the outer position. Running containers without a virtual machine is a new approach, alongside [[OrbStack]] and [[AppleNativeContainers]]. The project is days old, has one maintainer and has no first-person use.

## References

[repo]: https://github.com/fzakaria/tabc "fzakaria/tabc repository"
