---
title: casdoor
radar_quadrant: Platforms
radar_ring: Assess
radar_position: inner
---

# casdoor

casdoor is an open-source, AI-first Identity and Access Management (IAM) platform and MCP gateway, developed under the casbin organisation. Written in Go, it provides authentication and SSO across OAuth 2.0, OIDC, SAML, CAS, LDAP, SCIM, WebAuthn, TOTP, MFA, Face ID, Google Workspace, and Azure AD — deployable as a single Docker container. The project has approximately 13,600 GitHub stars and was last updated in May 2026.

Beyond standard IAM, casdoor has evolved into an AI agent authentication layer: it functions as an MCP (Model Context Protocol) gateway and supports Agent-to-Agent (A2A) auth, controlling which AI agents can access which tools and APIs under which identity context. This positions it at the intersection of identity management and agentic AI infrastructure.

## Radar Assessment

Placed in **Platforms / Assess / inner**.

casdoor covers the full SSO and federation protocol surface (OAuth2, OIDC, SAML, LDAP, WebAuthn) that most projects need from an identity provider, and does so in a single deployable container — a lower operational overhead than Keycloak. The addition of MCP gateway and A2A auth capabilities is the distinctive angle: as AI agents proliferate, the question of which agent is authenticated to call which tool becomes a real infrastructure concern, and casdoor is one of the first IAM platforms to address it natively.

Inner position reflects 13,600 stars, active maintenance, Docker Compose quickstart, and direct complementarity with the MCP blip already on this radar. The MCP gateway capability makes it uniquely applicable to any project combining user-facing auth with an AI agent layer. Permify (Platforms/Assess/inner) covers the authorization (ReBAC/RBAC) layer; casdoor covers authentication and SSO — the two are complementary rather than competing.

Trial gate: casdoor deployed as the auth provider for at least one real application with OAuth2/OIDC SSO verified, and optionally one MCP tool access policy enforced via the gateway.
