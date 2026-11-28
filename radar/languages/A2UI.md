---
title: A2UI
type: framework
created: 2026-11-28
last_updated: 2026-11-28
related: []
sources: ["https://a2ui.org/", "https://github.com/a2ui-project/a2ui"]
radar_quadrant: Languages & Frameworks
radar_ring: Assess
radar_position: inner
---

# A2UI

AI agents often need to show more than text: a form, a card or a list of choices that fits the task at hand. Letting an agent write and run UI code is risky, and the result rarely matches the app's own look.

## What It Is

[A2UI][site] is an open-source generative UI framework. The agent sends declarative JSON messages that pick from a catalog of components the developer has registered. Native renderers on the client then draw those components. The agent never sends executable code, so the app keeps its own design system and security model.

## Platforms and Specification

The site presents a v1.0 specification. Renderers exist for React, Angular, Lit, Flutter, SwiftUI and Jetpack Compose. An online playground lets developers try the protocol before they integrate it.

## Repository Signals

As of 2026-11-28 the [repository][repo] has 18,918 stars and 507 open issues and pull requests. It was created on 2025-09-24 and is licensed under Apache 2.0.

## Radar Assessment

A2UI is placed in **Assess** at the inner position. It has a published v1.0 specification, renderers for six UI toolkits and strong community interest, and it addresses a common need for agent products. It has no first-person use yet.

## References

[site]: https://a2ui.org/ "A2UI website"
[repo]: https://github.com/a2ui-project/a2ui "a2ui-project/a2ui repository"
