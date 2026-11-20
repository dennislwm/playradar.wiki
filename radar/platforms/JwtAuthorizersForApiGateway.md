---
title: JWT Authorizers for API Gateway
type: platform
created: 2026-11-20
last_updated: 2026-11-20
related: ["[[AWS Bedrock AgentCore]]"]
sources: ["https://aws.amazon.com/blogs/compute/securing-rest-apis-with-jwt-authorizers-in-amazon-api-gateway/"]
radar_quadrant: Platforms
radar_ring: Assess
radar_position: center
---

# JWT Authorizers for API Gateway

Teams that already run an OpenID Connect identity provider want their APIs to accept its tokens. For Amazon API Gateway REST APIs, the built-in authorizer accepted only Amazon Cognito tokens, so other providers needed a custom Lambda function to fetch signing keys, verify each token and return a permission policy. [AWS announced JWT authorizers for REST APIs on 17 November 2026][blog], which validate tokens inside API Gateway itself.

The owner declares the trusted issuers, accepted audiences, permitted signing algorithms and any extra claims a token must carry. Requests with a missing, expired or untrusted token get a 401, and a valid token that lacks a required scope or fails a claim rule gets a 403. A method can require scopes, and one authorizer can trust up to 10 issuers, which helps during a migration between identity providers. The post walks through Okta, Auth0, Microsoft Entra ID and Cognito.

The post lists limits. Tokens are not checked for revocation, so short lifetimes are advised for sensitive operations. An authorizer reads the token from a single header, and the issuer URL must be publicly accessible. Signing keys are cached for about 60 minutes. Entra ID client-credentials tokens carry roles rather than scopes, so role checks need a separate audience per caller or a Lambda authorizer. The authors say Lambda authorizers remain the right choice for custom logic, token introspection or non-JWT credentials.

The feature is available in all commercial AWS Regions, the GovCloud (US) Regions and the China Regions.

## Radar Assessment

JWT Authorizers for API Gateway is placed in **Assess** at the center position. It removes a function from the request path for a common pattern and fits the same AWS stack as the AgentCore blip. The evidence is the vendor's own announcement, published days before review, and there is no first-person use, so the ring is Assess.

## References

[blog]: https://aws.amazon.com/blogs/compute/securing-rest-apis-with-jwt-authorizers-in-amazon-api-gateway/ "Securing REST APIs with JWT authorizers in Amazon API Gateway, AWS Compute Blog"

- [blog]
