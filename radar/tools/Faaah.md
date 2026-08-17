---
title: faaah
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# faaah

faaah (Filesystem As An AI Handler) is an open-source project that lets a user reuse an existing AI agent subscription (such as a Claude Code or similar CLI-based agent seat) as a general-purpose AI backend for other applications, by communicating through text files on disk rather than a metered API. The project is hosted at [sebastiancarlos/faaah][1], is MIT licensed, and was created in August 2026.

The underlying mechanism watches a filesystem location for request files, feeds them to the already-authenticated agent CLI, and writes the response back to disk — effectively turning a seat-based subscription into a request/response API without incurring separate per-token API billing.

## Radar Assessment

Placed in **Tools / Assess / outer**.

faaah addresses a narrow but real cost problem: seat-based agent subscriptions and metered API access are billed separately, and this project lets a subscription seat stand in for API calls in other tooling. That is a genuine niche use case, not a general-purpose integration technique.

It is very early: created within the last two weeks, a small star count, and no track record of production use anywhere. Assess is appropriate pending evidence the approach is robust (file-watching reliability, latency, error handling) and pending any first-person trial.

## References

[1]: https://github.com/sebastiancarlos/faaah
