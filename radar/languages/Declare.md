---
title: Declare
type: language
created: 2026-11-28
last_updated: 2026-11-28
related: []
sources: ["https://github.com/davidtemkin/declarelang"]
radar_quadrant: Languages & Frameworks
radar_ring: Assess
radar_position: outer
---

# Declare

Modern web UI frameworks re-render and diff views when data changes, and they need a build step. Both add code that people and AI assistants must get right.

## What It Is

[Declare][repo] is a statically typed, reactive language for user interfaces, by David Temkin, described as the heir to OpenLaszlo. The view tree is written in square brackets. Logic and constraints are TypeScript inside curly braces. The runtime keeps each constraint true, so there are no re-renders, diffing or hooks. The compiler runs in the browser or in Node, so no build step is needed. A verify tool and an in-app inspector are included.

## Reported Results

The project homepage and a reference calendar app are written in Declare. The author reports that the 568-line calendar app ships at 177 KB gzipped.

## Repository Signals

As of 2026-11-28 the repository has 127 stars and 22 open issues and pull requests. It was created on 2026-07-08, is licensed under MIT and has no published releases.

## Radar Assessment

Declare is placed in **Assess** at the outer position. Constraint-based reactivity without a build step is a distinct approach. The language is new, has no releases, and AI assistants have little prior knowledge of it, which weakens its pitch as a language for working with AI. It has no first-person use.

## References

[repo]: https://github.com/davidtemkin/declarelang "davidtemkin/declarelang repository"
