---
title: tabernetes
type: platform
created: 2026-12-07
last_updated: 2026-12-07
related: ["[[Tabc]]"]
sources: ["https://github.com/fzakaria/tabernetes"]
radar_quadrant: Platforms
radar_ring: Assess
radar_position: outer
---

# tabernetes

Browsers on phones and laptops hold idle processing power that a Kubernetes cluster cannot normally use.

## What It Is

[tabernetes][repo] is a Kubernetes cluster whose nodes are browser tabs. A visitor opens a web page and presses Join, and the tab becomes a node. One agent next to the API server acts as the kubelet for every tab. Pods start through [[Tabc]], which boots a Linux kernel compiled to WebAssembly inside the tab. Closing the tab removes the node and Kubernetes reschedules its pods.

## Requirements and Limits

A pod is limited to one container, one CPU and 128 to 256 MiB of memory. There is no `kubectl exec`, no init containers, no config maps and no secrets. The README warns that a pod on a tab is a stranger's browser speaking from the cluster's machine, and that the tab can read all of the pod's memory. Deployment needs an x86-64 Linux host with systemd and root access.

## Repository Signals

As of 2026-12-07 the repository has 370 stars and no open issues. It was created on 2026-11-27 and is licensed under MIT. It has a single maintainer.

## Radar Assessment

tabernetes is placed in **Assess** at the outer position. It is days old and demonstration-grade, and it depends on [[Tabc]], which is itself new. There is no first-person use.

## References

[repo]: https://github.com/fzakaria/tabernetes "fzakaria/tabernetes repository"
