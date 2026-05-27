---
title: PocketBase
radar_quadrant: Platforms
radar_ring: Assess
radar_position: inner
---

# PocketBase

PocketBase is an open-source backend platform distributed as a single Go binary. It bundles a SQLite database, user authentication, file storage, a REST and realtime subscriptions API, and an admin web UI into one self-contained executable. First released in 2022, it is actively maintained and has been adopted in production by solo developers and small teams.

## Radar Assessment

Most backend projects require deploying and configuring multiple services: a database, an auth provider, a file storage solution, and an API layer. PocketBase collapses this into a single binary that can be run on any server or VPS with no dependencies. The admin UI allows schema management without writing migrations, and the JavaScript SDK covers most frontend integration scenarios.

Placed in Assess at inner position because PocketBase represents a legitimate architectural pattern — the single-binary backend — that is worth evaluating for personal projects, prototypes, and small-scale applications where the operational overhead of a full stack is disproportionate. Its SQLite foundation makes it unsuitable for high-write concurrent workloads, but for the applications where it fits, it removes a significant amount of infrastructure friction.

The inner position reflects that developers building small tools or side projects should be actively evaluating it rather than defaulting to heavier stacks. Trial gate: a PocketBase instance deployed as the backend for a working application with at least auth and data storage in use.
