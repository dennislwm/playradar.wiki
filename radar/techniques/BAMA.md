---
title: BAMA
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# BAMA

Building a native Mac app with an AI agent tends to produce an unstructured build with no checkpoints. BAMA (Build Any Mac App) is a set of agent skills that breaks the work into stages so an app can go from idea to the Dock in reviewable steps.

## How it works

In [BAMA][repo], the pipeline starts by cloning an app the user likes: the agent screenshots every screen and writes a screen index. It then turns screens into user stories with checkable acceptance criteria, grouped into milestones. The build stage delivers one story per commit, snapshots every page in light and dark mode, and runs tests. A `/bama` entry point inspects the project and picks the next skill.

## Components

- Design skills covering Liquid Glass styling, a design system with a selectable accent color, a 4 pt layout grid with misalignment checks, and app icon creation.
- Code guidance on Swift concurrency, SwiftData, OS integrations (hotkeys, menu bar, permissions), performance profiling and testing.
- Twelve build plans for small Mac apps, such as a window snapper and a clipboard history.
- Support for Claude Code, Codex and other agents.

## Origin

BAMA is by Dave Ebbelaar, under the MIT license, using Swift 6.2 and SwiftUI on macOS 26 and Xcode 26. The repository was created on 2026-10-24 and has about 1.3k stars and 11 commits. The clone stage requires computer use, which needs a Claude Pro or Max plan.

## Radar Assessment

BAMA sits in Assess, center position. The reusable idea is a staged, agent-driven build workflow with a checkpoint per user story. The quadrant was a near split between Techniques and Tools, and it is placed under Techniques for the workflow pattern. There is no first-person use yet.

## References

[repo]: https://github.com/daveebbelaar/bama
