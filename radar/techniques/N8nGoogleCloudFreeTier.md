---
title: n8n on Google Cloud Free Tier
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# n8n on Google Cloud Free Tier

n8n on Google Cloud Free Tier is a technique for running a self-hosted n8n workflow automation instance at zero ongoing cost by deploying it on Google Cloud's always-free e2-micro VM. The setup uses Docker to run n8n with a Postgres database, a reverse proxy for HTTPS, and a static external IP — all within the free tier's resource limits.

## Radar Assessment

Self-hosting n8n on a paid VPS is the standard path but introduces a recurring cost. Google Cloud's always-free tier provides a permanent e2-micro VM (2 vCPUs burst, 1 GB RAM) in specific regions with no time expiry, sufficient for personal or low-volume n8n deployments. The technique requires a Google Cloud account, familiarity with Docker Compose, and a domain for HTTPS.

Placed in Assess at center position because the free tier resource constraints (1 GB RAM, shared CPU) limit the technique to light workloads — personal automations, low-frequency integrations, development environments. It is not suitable for production deployments with concurrent workflow executions or heavy data processing. The center position reflects that the technique is directly applicable to solo developers and hobbyists who want n8n without a hosting bill, but reaches its ceiling quickly as automation volume grows.

See also the k3s on Oracle Cloud Free Tier blip for a comparable zero-cost self-hosting pattern on a more resource-generous free tier.
