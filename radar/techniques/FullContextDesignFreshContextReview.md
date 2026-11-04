---
title: Full-Context Design, Fresh-Context Review
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Full-Context Design, Fresh-Context Review

A single agent that designs a feature tends to carry its own unstated assumptions into the specification. It then reviews the specification with the same blind spots. This pattern separates the two jobs so that the reviewer does not share the author's context.

## The pattern

In Google's [elephant-goldfish-model][repo], an "elephant" agent with full project context drafts the specification. "Goldfish" reviewers, which have not seen the earlier conversation, examine the draft and the source it references. A human then makes the trade-offs and approves the design before anything is built. The project summarizes the idea as "Design with an elephant. Review with a goldfish."

## Example implementation

The EGM plugin packages the pattern as skills for brainstorming, drafting, resolving issues, bootstrapping, reviewing, running a review loop and reporting drift. The skills run under an `/egm:` prefix in Claude Code and Antigravity, and through the skill picker in Codex. Reviews need an agent that can create fresh subagent contexts, and EGM stops the review if it cannot.

## Limits

The documentation states that reviews do not replace tests or human judgment. The project is not an officially supported Google product, and it has 52 open issues, including some agent-specific command problems.

## Relation to existing blips

The pattern shares fresh-context roles with File-Passing Small-Model Solve Pipeline. That pipeline solves programming problems, while this one reviews designs. The two are linked, not merged.

## Radar Assessment

The technique sits in Assess, inner position. The pattern is clear and reusable, and adoption is strong: the repository is Apache-2.0, was created on 2026-09-13 and has about 11.5k stars. There is no first-person production use yet.

## References

[repo]: https://github.com/google/elephant-goldfish-model
