---
title: Tests as Data
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Tests as Data

When AI writes most of the code, the developer becomes its customer, and the tests become the main way to check the result. AI-written tests tend to be voluminous, hard to read, coupled to implementation, and sometimes confirm existing bugs. Tests as data keeps the checks at the customer level, written as plain text a person can review. The idea is set out in an [article by Matteo Vaccari][article], a Thoughtworks Technical Principal, published on martinfowler.com on 2026-11-11.

## The Pattern

The article proposes these elements:

- Customer-level tests written as text tables, with one stateless row per case, or as a small domain-specific language.
- A runner that an agent can generate cheaply.
- Assertions in the language that cannot be left out.
- Printers that render UI or state as diffable text.
- Approved scenarios and approved logs, where a human signs off on the output.
- Test data kept where agents cannot edit it in CI.

## Limits

The article has its own limits-of-applicability section. It is a single practitioner's view, and its evidence is mostly anecdotal.

## Related Radar Entries

- [[AgenticTestPyramid]]: a test strategy that separates deterministic and non-deterministic layers.
- [[ConventionRuleDiffReview]]: scoring agent diffs against written rules.
- [[ExploringGenerativeAI]]: the memo series on the same site.

## Radar Assessment

Tests as Data is placed in Assess at inner position. It addresses a clear problem, reviewing agent-written tests, with an approach that is cheap to try. The source is one article with anecdotal evidence, and there is no first-person use, so the ring is Assess.

## References

[article]: https://martinfowler.com/articles/tests-as-data.html
