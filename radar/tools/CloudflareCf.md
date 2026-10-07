---
title: cloudflare/cf
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# cloudflare/cf

AI agents that manage Cloudflare resources through a command line built for humans waste tokens and guess at commands. cf is an [open-beta TypeScript CLI for the Cloudflare API][cf-repo], installed through npm, that is designed for agents: they can discover commands through search and steering, and output is available as readable JSON or a condensed form that saves tokens. It states that it covers the entire Cloudflare API.

## Radar Assessment

The outcome is cheaper, more reliable agent-driven infrastructure work on Cloudflare. cf also introduces a typed `cloudflare.config.ts` configuration file, beginning with Workers, and uses Vite as its default build tool and development server.

The project is young and unfinished. It is in open beta rather than general availability, was created on 2026-09-21, has about 800 stars and 89 open issues, and its README does not document gaps in API coverage or rate limits.

It relates to [[CloudflareWorkers]] as a way to manage that platform, and to [[CLIPrintingPress]] and [[CliAnything]], which also turn existing interfaces into agent-friendly command lines.

cf sits in Assess. It comes from the platform vendor and is under daily development, but there is no first-person use and the beta status leaves coverage unproven.

## References

[cf-repo]: https://github.com/cloudflare/cf
