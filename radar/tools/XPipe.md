---
title: XPipe
type: tool
created: 2026-05-26
last_updated: 2026-05-26
related: ["[[radar/tools/TailscaleSynology]]", "[[radar/techniques/WireGuardTunnel]]", "[[radar/platforms/Defguard]]", "[[radar/techniques/HomelabBackupStrategies]]"]
sources: ["https://github.com/xpipe-io/xpipe"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# XPipe

Desktop connection manager for SSH, Docker, Kubernetes, and other remote systems. Provides a unified shell environment and file browser across all connected infrastructure from a single GUI, with automatic multi-hop SSH tunnel handling.

## What It Does

XPipe replaces the ad-hoc combination of SSH config files, jump host commands, separate Docker management tools, and Kubernetes context switching with a single desktop application. You define your infrastructure once — servers, Docker hosts, Kubernetes contexts, cloud accounts — and XPipe manages the connection mechanics automatically.

From the XPipe interface:

- Open a shell to any defined system, including hosts reachable only through SSH jump chains
- Browse the filesystem of any connected system with a graphical file manager
- Manage Docker containers (start, stop, inspect, exec) without memorising host addresses
- Navigate Kubernetes resources across configured contexts
- Transfer files between local and remote systems or between two remote systems

Multi-hop connections (SSH through a bastion to an internal host) are handled automatically once the topology is defined. Reconnecting to a system requires one click rather than reconstructing the SSH chain from memory.

## Homelab Context

For a homelab with several VMs, a NAS, Docker hosts, and possibly a k3s cluster, the proliferation of connection methods grows quickly. XPipe consolidates this into one place. It complements the network-layer tools on the radar: [[radar/tools/TailscaleSynology]] and [[radar/techniques/WireGuardTunnel]] handle how devices can reach each other; XPipe handles the day-to-day interaction with those devices once reachable.

## Licensing

Free for personal use. A professional licence adds team-sharing features and additional integrations. Linux, macOS, and Windows are supported.

## Radar Assessment

XPipe sits in the **Assess** ring of the **Tools** quadrant, at inner position. First studied via the GitHub repository (2024-08-03). Inner position reflects direct applicability to any infrastructure operator managing more than two or three remote systems, free personal licence, and strong complementarity with the homelab networking blips already on the radar. Remaining gate before Trial is use as the primary connection manager for all remote systems in an active homelab over at least one month, replacing ad-hoc SSH config and separate Docker management.
