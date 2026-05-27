---
title: NetBird
type: platform
created: 2026-05-26
last_updated: 2026-05-26
related: ["[[radar/platforms/Defguard]]", "[[radar/tools/TailscaleSynology]]", "[[radar/techniques/CIOverlayVPNAccess]]"]
sources: ["https://netbird.io/"]
radar_quadrant: Platforms
radar_ring: Assess
radar_position: inner
---

# NetBird

Open-source mesh VPN platform built on WireGuard with a self-hostable management plane. Automates peer discovery, key distribution, and access control across any mix of machines — replacing manual WireGuard peer configuration with a centralised control server.

## The Problem It Solves

WireGuard provides fast, secure point-to-point tunnels but has no management layer. Each peer requires manual configuration of every other peer's public key and allowed IPs. In a homelab or small team with a dozen nodes across multiple networks, this configuration matrix becomes a maintenance burden. Adding or removing a node requires updating every other machine's config.

NetBird adds a management server that handles this automatically. Clients register with the server, receive peer lists, and form a full-mesh encrypted network without manual key exchange.

## Architecture

NetBird separates the data plane (WireGuard tunnels, peer-to-peer when possible, TURN relay as fallback) from the control plane (management server handling peer registry, key distribution, and ACL policy). The management server can be self-hosted via Docker Compose or used as a SaaS (netbird.io).

Core capabilities:

- **Zero-config mesh** — install client, authenticate, join network; no manual WireGuard peer config
- **Access control policies** — group-based rules defining which machines can reach which; managed centrally
- **NAT traversal** — peers connect directly where possible; TURN relay where NAT blocks direct connection
- **Multi-platform client** — Linux, macOS, Windows, iOS, Android
- **SSO integration** — authentication via Google, Azure AD, Okta, or self-hosted IdP

## Positioning vs Alternatives

NetBird occupies the same space as Tailscale (SaaS, no self-hosting of control plane) and defguard (see [[radar/platforms/Defguard]], identity and SSO focus beyond mesh VPN). NetBird's distinguishing property is open-source self-hostable management with no per-seat pricing when self-hosted.

## Radar Assessment

NetBird sits in the **Assess** ring of the **Platforms** quadrant, at inner position. First studied via netbird.io (2024-10-12). WireGuard mesh management is a recurring homelab problem — WireGuard alone requires manual peer configuration that doesn't scale past a handful of nodes. NetBird solves this with an open-source management plane that self-hosters can run on their own infrastructure. Complements defguard (identity/authz focus) and CI Overlay VPN Access (ephemeral runner access pattern). Inner position reflects a clear self-hosted trial path (Docker Compose management server, two clients) and direct applicability to multi-node homelab networking. Remaining gate before Trial is a self-hosted management server with at least three nodes and one ACL policy verified.
