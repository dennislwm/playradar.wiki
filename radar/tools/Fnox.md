---
title: fnox
type: tool
created: 2026-05-19
last_updated: 2026-05-19
related: ["[[Playradar]]", "[[radar/tools/Varlock]]", "[[radar/tools/Infisical]]"]
sources: ["https://fnox.jdx.dev/"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# fnox

A CLI tool for managing secrets across development and production environments. Secrets are either encrypted and committed directly to the git repository (using age, AWS KMS, or GCP KMS) or referenced at runtime from cloud providers including AWS Secrets Manager, Azure Key Vault, 1Password, Bitwarden, and Infisical.

## Core Design

fnox uses TOML configuration files (`fnox.toml`) that declare secret sources and profile mappings. Secrets pulled from cloud providers are resolved at runtime; secrets stored locally are encrypted at rest and decrypted on demand. Shell integration injects resolved values into the process environment without writing to disk.

Profile support allows different secret sets for development, staging, and production environments within the same configuration file.

## Encryption Backends

| Backend | Use case |
|---|---|
| age | Local key-based encryption; no cloud dependency |
| AWS KMS | KMS-managed key; integrates with IAM |
| GCP KMS | Cloud KMS key; integrates with GCP IAM |

## Cloud Provider Integration

Fetches secrets at runtime from AWS Secrets Manager, Azure Key Vault, 1Password, Bitwarden, and Infisical. Provider-specific configuration is declared in `fnox.toml`; no code changes are required in the consuming application.

## Comparison to Adjacent Tools

Varlock (Trial/inner) focuses on schema-first env configuration for AI-safe context sharing; fnox focuses on encrypted secret storage and multi-provider secret fetching. Infisical (Assess/inner) is a centralised secrets platform with a dashboard and team access controls; fnox is a single-developer CLI without a server component. The three tools address different points on the secrets management spectrum.

## Radar Assessment

fnox sits in the **Assess** ring of the **Tools** quadrant, at center position. First studied via fnox.jdx.dev on 2026-05-19; no personal use. The git-encryption approach (age/KMS) is a distinct pattern from both Varlock (schema-first env config) and Infisical (centralised platform), warranting its own blip. Center position reflects that a trial is feasible but lower urgency given two already-assessed tools in the same secrets space — Infisical at inner and Varlock in Trial. The remaining gate is a concrete gap that neither Varlock nor Infisical fills in an active project.
