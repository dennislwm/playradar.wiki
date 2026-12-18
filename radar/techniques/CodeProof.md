---
title: code-proof
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# code-proof

AI reviews can claim code is correct without evidence. code-proof has an agent use the Lean 4 proof checker to find bugs, or prove certain ones absent, and say what was not checked.

## What It Does

The [agent skill][repo] offers three depths: a quick check of a few functions in any language, a multi-function check taking days or weeks, and a certification path that proves C code free of undefined behaviour.

## Limits

Certification covers only C on 64-bit Linux. Lean can run code while compiling, and the skill provides no sandbox.

## Maturity Signals

Published by Meta's research organisation, [created on 2026-12-09][api], with 416 stars at review.

## Radar Assessment

Placed in Assess within Techniques. Honest, machine-checked review is promising, but the project is very new and has no confirmed first-person use.

## References

[repo]: https://github.com/facebookresearch/code-proof
[api]: https://api.github.com/repos/facebookresearch/code-proof
