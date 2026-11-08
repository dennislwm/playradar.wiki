---
title: Proof-Driven Development
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# Proof-Driven Development

Coding agents write code faster than people can review it. The [GitHub Next PDD Kit page][pdd] lists the resulting problems: plans are not binding, agent-written tests check what was built rather than what was intended, line-by-line review does not scale, and a model writing its own weak spec gives false assurance, which the page calls "vibe verification". Proof-Driven Development asks which parts of a requirement can be proved, and which can only be tested.

## The pattern

The team answers questions about a feature, and the answers are recorded in an intent artifact. The artifact links plain-language intent to a formal spec. Parts that can be formalized become specs for [Verus][verus], a Rust proof tool, and are proved for all inputs. Parts that cannot be proved become informal specs checked with tests. Every result is labelled either formal verification or empirical evidence, so a reader can see how much was proved and how much is trusted.

## Review loop

A coding agent writes the code and the proof, and Verus checks them. An LLM reviewer then looks for requirements that are neither proved nor tested. A mutation check plants one bug per clause to confirm the checks catch it. Pull requests act as receipts that list what was proved and what was trusted.

## Current state and limits

The idea is published as a research prototype from GitHub Next in collaboration with Microsoft Research, and is described as the formal-methods counterpart to [Spec Kit][speckit] for Spec-Driven Development. It runs inside [Chopin][chopin], a planning tool. It verifies Rust only today, and proofs take real effort. No public PDD Kit repository or license was found.

## Radar Assessment

The technique sits in Assess, center position. Separating proved claims from tested claims is reusable beyond the prototype and addresses a real gap in agent-written code. The evidence is one research source, there is no released tool and there is no first-person use, so it is worth exploring rather than adopting.

## References

[pdd]: https://githubnext.com/projects/pdd-kit/
[verus]: https://github.com/verus-lang/verus
[speckit]: https://github.com/github/spec-kit
[chopin]: https://githubnext.com/projects/chopin
