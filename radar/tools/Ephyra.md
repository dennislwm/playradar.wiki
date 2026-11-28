---
title: ephyra
type: tool
created: 2026-11-28
last_updated: 2026-11-28
related: ["[[Hypothesis]]", "[[AgentBuiltPropertyTesting]]"]
sources: ["https://github.com/datadog-labs/ephyra"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# ephyra

Complex software such as databases has bugs that hand-written example tests do not reach. Property-based testing helps, but someone must still write generators that exercise the hard parts of the code.

## What It Is

[ephyra][repo] is a property-based testing library written in Rust by Datadog Systems Research and designed for agent-driven testing. It starts with a simple test-case generator, measures code coverage and then rewrites the generator to reach new code. Coverage-guided fuzzing mutates the inputs. ephyra changes the generator itself. A command-line tool runs tests and prints guidance.

## Reported Results

The project reports more than 70 bugs found in SQLite, 20 in PostgreSQL and 25 in Lean, as well as bugs in FoundationDB and TigerBeetle.

## Requirements and Limits

The README says almost all of the code is experimental and subject to change. The example dependency is version 0.0.1.

## Repository Signals

As of 2026-11-28 the repository has 454 stars and 83 open issues and pull requests. It was created on 2026-10-16 and is licensed under MIT.

## Radar Assessment

ephyra is placed in **Assess** at the center position. Its reported bug count in mature databases is a strong signal, and it is a concrete tool for the [[AgentBuiltPropertyTesting]] technique next to [[Hypothesis]] for Python. It is experimental at version 0.0.1 and has no first-person use.

## References

[repo]: https://github.com/datadog-labs/ephyra "datadog-labs/ephyra repository"
