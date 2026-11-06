---
title: Cedar
radar_quadrant: Languages
radar_ring: Assess
radar_position: center
---

# Cedar

Permission rules that are hard-coded into application code are difficult to audit and slow to change, because every adjustment needs a code release. Cedar is an open-source language for writing and enforcing authorization policies, designed so that access rules live outside the application.

## How it works

The [Cedar README][cedar] describes it as "a language for writing and enforcing authorization policies in your applications." Policies kept separate from application code can be independently authored, updated, analyzed and audited. A schema validator checks policies for consistency, which catches mistakes before they reach production.

## Implementation

Cedar is implemented in Rust and distributed through Cargo. A WebAssembly binding makes the same engine available to JavaScript and TypeScript applications.

## Maturity

The [GitHub repository][cedar-api] shows an Apache-2.0 license, about 1,800 stars and 190 open issues. The repository was created in April 2023.

## Radar Assessment

Cedar sits in Assess, center position. It addresses a clear problem, separating who may do what from the code that does it, and has a licence and community that suggest it is worth exploring. There is no first-person production use yet, so it stays in Assess.

## References

[cedar]: https://github.com/cedar-policy/cedar
[cedar-api]: https://api.github.com/repos/cedar-policy/cedar
