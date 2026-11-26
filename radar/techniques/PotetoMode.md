---
title: poteto-mode
type: technique
created: 2026-11-26
last_updated: 2026-11-26
related: []
sources: ["https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# poteto-mode

Coding agents drift into long replies, ad hoc delegation and unverified claims unless their working rules are written down. A team that wants consistent behavior needs those rules in a form the agent can load on demand.

## What It Is

poteto-mode is a [110-line skill file][skill] in the Cursor plugins repository. It describes an agent style for concise, detailed responses, deliberate subagents, plain prose, simple code and verified work. It asks for a restated goal on the first message and for naming the principle behind each decision. About 20 named principles are grouped under Core, Architecture, Verification, Delegation and Meta, for example "Prove It Works" and "Never Block on the Human". The skill is set to run only when invoked by name.

## Delegation and Autonomy

The skill tells the agent to run subagents in the background and to pick a model for each role, with a three-model panel for reviews. Reversible work and external actions proceed without asking. Irreversible actions always pause for the user: force-pushes to shared branches, deploys, data deletion and customer messages. About two dozen playbooks, such as Bug fix, Feature, Opening a PR and Shipping, route common work.

## Repository Signals

The [parent repository][repo] was created on 2026-01-23 and has 19,438 stars and 700 open issues. GitHub reports no license. The file names Cursor-specific tools and model IDs, so it does not transfer unchanged to other environments.

## Radar Assessment

poteto-mode is placed in **Assess** at the inner position. The reusable idea is a principle-indexed rule set with a fixed pause list for irreversible actions. The file is tied to Cursor and there is no first-person use, so the ring is Assess.

## References

[skill]: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md "poteto-mode SKILL.md, cursor/plugins"
[repo]: https://github.com/cursor/plugins "cursor/plugins repository"

- [skill]
- [repo]
