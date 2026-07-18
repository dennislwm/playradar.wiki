---
title: DSL-Constrained LLM Generation
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# DSL-Constrained LLM Generation

Large language models are unreliable when asked for open-ended output, because
there are countless ways for a result to be slightly wrong and no automatic way
to catch it. DSL-Constrained LLM Generation narrows the target: instead of
freeform code, the model emits statements in a small, purpose-built
domain-specific language that the team controls and can validate. The
originating argument is that [DSLs make LLMs more reliable because the models
respond so well to a few in-context examples][dsls], so a constrained vocabulary
removes most of the room for error.

## Radar Assessment

Assess. This is a production-reliability pattern with clear mechanics, but it
has not yet been used first-person in the user's own production pipeline. Inner
position reflects the strength and specificity of the idea; the ring holds at
Assess pending hands-on production use, which is the gate for Trial.

## The Technique

The reliability comes from three properties of a DSL:

- Constrained vocabulary: a general language like Java offers many ways to
  express the same intent, while a DSL strips that variance away and pairs well
  with a handful of in-context examples.
- Deterministic validation: a DSL ships with parsers, type checkers, or
  compilers that catch invalid output without human review.
- Domain-level error messages: validators return feedback phrased in domain
  terms rather than stack traces, which lets the model repair its own output in
  an autonomous loop.

Work proceeds in two phases. First the model acts as a brainstorming partner to
iterate on the abstraction itself. Once the DSL is established, it becomes a
natural-language interface where English descriptions map directly to generated
code. The DSL, not the prompt, is the enduring asset.

## Why It Matters

The pattern converts an unpredictable generator into a constrained one whose
output can be trusted and automatically checked, which is what makes an LLM
dependable enough for production use.

## References

- [DSLs Enable Reliable Use of LLMs, Unmesh Joshi, martinfowler.com][dsls]

[dsls]: https://martinfowler.com/articles/llm-and-dsls.html
