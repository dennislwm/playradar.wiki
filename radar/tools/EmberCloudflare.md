---
title: ember-cloudflare
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# ember-cloudflare

Team chat is usually rented per seat, and the message history sits with the vendor. ember-cloudflare is an open-source chat app, inspired by Slack and Campfire, that deploys into the user's own Cloudflare account with one click.

## What It Does

The [repository README][repo] lists rooms, threads, direct messages, files, search, and Slack-compatible incoming webhooks. An optional `@ember` assistant uses Cloudflare AI Gateway or Workers AI.

## Architecture

Messages are stored in Durable Objects and files in R2, inside the account that deployed it. The README claims a flat cost of $5 per month and full message retention. The pricing comparison with Slack is the project's own, dated October 2026.

## Constraints

The README's claim of browser tests on seven emulated phones is self-reported. A SECURITY.md is present. No release or version was visible on the repository page when checked.

## Project Status

The repository was created on 2026-10-12 under the MIT license and had 1,112 stars and 18 open issues when checked, according to the [GitHub API][api].

## Related Radar Entries

- [[CloudflareCf]]: Cloudflare tooling on the radar.

## Radar Assessment

ember-cloudflare is placed in Assess at inner position. It offers ownership of chat data at a low platform cost, and the project is only about a month old. Cost and testing claims come from the project itself, and there is no first-person use, so the ring is Assess.

## References

[repo]: https://github.com/NYLLON-SOFTWARE/ember-cloudflare
[api]: https://api.github.com/repos/NYLLON-SOFTWARE/ember-cloudflare
