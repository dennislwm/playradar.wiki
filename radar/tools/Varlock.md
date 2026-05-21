---
title: Varlock
type: tool
created: 2026-05-19
last_updated: 2026-05-19
related: ["[[Playradar]]", "[[radar/tools/Infisical]]"]
sources: ["https://varlock.dev/"]
radar_quadrant: Tools
radar_ring: Trial
radar_position: inner
---

# Varlock

A security-focused environment variable management system that uses declarative `.env.schema` files as a single source of truth. Designed for AI-safe configuration: schema files give AI assistants full config context without exposing secret values.

## Core Design

Traditional `.env` files store both structure and secrets in the same file. Varlock separates them: a `.env.schema` file declares variable names, types, documentation, and sensitivity markers; actual values live in separate, gitignored files or are pulled from secret providers at runtime.

Schema decorators:

| Decorator | Purpose |
|---|---|
| `@sensitive` | Marks a variable as a secret — redacted from logs and AI context |
| `@required` | Validation fails at startup if absent |
| `@type` | Generates TypeScript types from the schema |
| `@docs` | Inline documentation surfaced to AI agents and developers |

## AI Safety

The schema file is safe to commit and share with AI assistants. An AI agent reading `.env.schema` understands the full configuration surface — variable names, types, purpose — without seeing any values. This prevents accidental secret leakage to external AI services while preserving configuration context for code generation and debugging.

## Drop-in Dotenv Replacement

Varlock replaces `dotenv/config` with `varlock/auto-load`. No other application code changes are required. The `varlock run` command injects validated variables into any process, supporting Python, Go, Node.js, and other runtimes.

## Environment Layering

Values are resolved in priority order: process environment variables, local git-ignored overrides, environment-specific files, schema defaults. Layers can compose values using function calls.

## Secret Provider Integration

Pulls secrets at runtime from: 1Password, Infisical, AWS Secrets Manager, Azure Key Vault, Google Secret Manager, Bitwarden, or any CLI tool via function call syntax.

## Security Features

- Built-in `varlock scan` for leak detection
- Runtime redaction of sensitive values from logs and responses
- Git hook integration to catch leaks before commits
- Local override encryption

## Installation

```bash
npx varlock init
brew install varlock
```

## Radar Assessment

Varlock sits in the **Trial** ring of the **Tools** quadrant, at inner position. Production use confirmed across active projects as of 2026-05-19. The schema-first approach solves a real and growing problem — AI agents need config context but must not see secret values. Inner Trial reflects established production use, direct applicability to any project using dotenv, and strong fit with AI-assisted development workflows (Claude Code, Cursor, Codex). The remaining gate before Adopt is broader team adoption and validation across multiple project types.
