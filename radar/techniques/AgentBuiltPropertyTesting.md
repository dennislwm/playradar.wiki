---
title: Agent-Built Property Testing
type: technique
created: 2026-11-26
last_updated: 2026-11-26
related: ["[[Hypothesis]]"]
sources: ["https://recursion.wtf/posts/agents-and-property-tests/", "https://github.com/inanna-malick/agent-skills/blob/main/skills/proptest-praxis/SKILL.md"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Agent-Built Property Testing

Hand-written tests cover the cases a developer imagined. Bugs in custom data structures, query planners and graph algorithms tend to sit in the cases nobody imagined. Property-based testing checks a rule over many generated inputs, but building the machinery for it is slow work, so most codebases never get it.

## The Technique

A [blog post by Inanna Malick][post] describes using coding agents to build that machinery. The agent writes a simple reference implementation, generators that produce sequences of operations, and assertions that compare the real code against the reference. The Rust library proptest then generates cases and shrinks any failure to a minimal reproduction. The approach suits complex custom data structures and algorithms that have a simple correctness check.

## Workflow

A planning agent receives the [proptest-praxis skill][skill] together with leads from people who know the codebase. Worker agents then write the tests in parallel worktrees. The large discovery suite stays on its own branch. Each confirmed bug becomes a standalone pull request from the main branch that contains only a regression test and a minimal fix, verified to fail before the fix and pass after it. Security-relevant findings go through private reporting channels.

## Test Design Rules

The skill asks for oracles that are independent of the implementation, to avoid failures that both the code and the test share. It asks for generators to be checked for coverage, and for mutation testing to confirm that the harness catches a deliberately introduced fault.

## Reported Results

The author reports more than 100 correctness findings across Codex, jj, uv, Prometheus, Babel and rv. As of October 13, twelve fix pull requests had merged. The author also notes that some findings had limited impact. These figures are the author's own and were not independently verified.

## Radar Assessment

Agent-Built Property Testing is placed in **Assess** at the inner position. It is a reusable approach with a published skill and named case studies. The evidence is the author's own account, and there is no first-person use on the user's own code, so the ring is Assess. Trial would need the workflow run against the user's own codebase with at least one confirmed bug. The Python library [[Hypothesis]] covers the same idea at the library level.

## References

[post]: https://recursion.wtf/posts/agents-and-property-tests/ "Property Testing with Agent Swarms, Inanna Malick"
[skill]: https://github.com/inanna-malick/agent-skills/blob/main/skills/proptest-praxis/SKILL.md "proptest-praxis SKILL.md, inanna-malick/agent-skills"

- [post]
- [skill]
