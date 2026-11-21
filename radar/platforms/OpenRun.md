---
title: OpenRun
radar_quadrant: Platforms
radar_ring: Assess
radar_position: center
created: 2026-11-21
last_updated: 2026-11-21
related: []
---

# OpenRun

Teams build small internal web tools and then struggle to host them with sign-in, access rules and an audit trail. Hosted app platforms solve this but add cost and lock-in. A self-hosted platform lets the team keep the tools on its own servers.

## What It Is

[OpenRun][site] is an open-source, self-hosted platform that deploys web apps from Git. It ships as a single binary and runs apps on Docker, Podman or Kubernetes. The site lists single sign-on through OAuth, OIDC and SAML, role-based access control, audit logs, scale-to-zero, staged deployments and exposing apps over MCP. The [repository][repo] describes it as a deployment platform for teams to deploy internal tools, on a single node or on Kubernetes.

## Maturity Signals

The site announces the 1.0 release. The repository was created in April 2023 and has 1,002 stars, no open issues and an Apache-2.0 license. Its latest push at the time of review was 2026-11-20.

## Radar Assessment

OpenRun sits at Platforms, Assess, center. A 1.0 release, a permissive license and active development make it worth exploring. The user has not deployed it, so the ring stays at Assess. Trial would need one internal tool running on it in the user's own environment.

## References

[site]: https://openrun.dev/
[repo]: https://github.com/openrundev/openrun
