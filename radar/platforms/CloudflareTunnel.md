---
title: Cloudflare Tunnel
type: platform
created: 2026-05-26
last_updated: 2026-05-26
related: ["[[radar/tools/Pomerium]]", "[[radar/tools/TailscaleSynology]]", "[[radar/techniques/WireGuardTunnel]]", "[[radar/platforms/CloudflareWorkers]]", "[[radar/platforms/CloudflarePages]]"]
sources: ["https://www.cloudflare.com/products/tunnel/"]
radar_quadrant: Platforms
radar_ring: Assess
radar_position: inner
---

# Cloudflare Tunnel

Exposes self-hosted services to the internet via an outbound-only encrypted tunnel to Cloudflare's edge, without opening inbound firewall ports, configuring NAT traversal, or requiring a public IP address. Access policies are managed via Cloudflare Access (zero-trust).

## How It Works

A lightweight daemon (`cloudflared`) runs alongside the self-hosted service and establishes an outbound connection to Cloudflare's edge network. Cloudflare receives public HTTPS traffic at a custom domain and routes it through this tunnel to the service. No inbound ports need to be opened on the host firewall or home router.

The tunnel is registered via `cloudflared tunnel create` and attached to a DNS record. Traffic flowing through the tunnel can be gated by Cloudflare Access policies — requiring a specific email domain, SAML identity provider, or GitHub organisation membership before a request is forwarded to the origin.

## Use Cases

- Exposing a self-hosted web service (Gitea, Nextcloud, Vaultwarden) from a home or private network without a static IP or port forwarding
- Providing authenticated public access to internal development services without a VPN
- Bypassing CGNAT (carrier-grade NAT) where port forwarding is not available
- Zero-trust access to internal services for remote users using Cloudflare Access as the identity layer

## Comparison to Related Tools

| Tool | Model | Best for |
|---|---|---|
| **Cloudflare Tunnel** | Public internet access via Cloudflare edge; Cloudflare Access for auth | Exposing services to the internet without opening ports |
| **[[radar/tools/Pomerium]]** | Self-hosted identity-aware reverse proxy; any IdP | Zero-trust access without a Cloudflare dependency |
| **Tailscale / [[radar/techniques/WireGuardTunnel]]** | Private device-to-device mesh VPN | Private access between known devices; no public exposure |

Cloudflare Tunnel makes services publicly accessible (to anyone passing the Access policy). Tailscale/WireGuard keeps services private to enrolled devices. Pomerium is the self-hosted alternative for teams that cannot route traffic through Cloudflare.

## Radar Assessment

Cloudflare Tunnel sits in the **Assess** ring of the **Platforms** quadrant, at inner position. Already referenced in the [[radar/tools/Pomerium]] blip as "Cloudflare Tunnels" — this blip formalises its radar placement. Inner position reflects a free tier covering most personal and small-team use cases, a five-minute setup path (`cloudflared` install plus one DNS record), and strong complementarity with Cloudflare Pages, Workers, and Email Routing already on the radar. The full Cloudflare-stack combination (Pages + Workers + Email Routing + Tunnel + Access) covers static hosting, edge compute, email, and secure service exposure from a single account at zero cost for personal use. Remaining gate before Trial is a deployed tunnel fronting at least one self-hosted service with a Cloudflare Access policy verified end-to-end.
