---
title: Yogurt
type: tool
created: 2026-11-26
last_updated: 2026-11-26
related: []
sources: ["https://yogurt.so/", "https://github.com/FrigadeHQ/yogurt"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# Yogurt

Many meeting-notes services add a bot to the call or send recordings to a provider. That is a barrier for confidential meetings.

## What It Is

[Yogurt][site] is a free desktop app that records, transcribes and summarises meetings on the user's own computer, with no bot joining the call. The [source code][repo] is MIT-licensed. The project states that meeting data is not uploaded, and that notes come from a local open-weight model. It goes online for model downloads, update checks and an optional calendar link.

## Requirements and Limits

It needs at least 8 GB of RAM on an Apple silicon Mac, 64-bit Windows or 64-bit Ubuntu. Smaller computers get a less accurate transcription model. Other participants are not notified of recording, so the user must tell them. An optional MCP server, off by default, gives read-only access to meetings, including attendee names and emails. It has no per-app token, and a connected assistant may send what it reads to its own online model.

## Radar Assessment

Yogurt is placed in **Assess** at the inner position. Local processing removes the main objection to meeting assistants. Its privacy statements come from the project and have not been checked against the code, and there is no first-person use.

## References

[site]: https://yogurt.so/ "Yogurt"
[repo]: https://github.com/FrigadeHQ/yogurt "FrigadeHQ/yogurt repository"
