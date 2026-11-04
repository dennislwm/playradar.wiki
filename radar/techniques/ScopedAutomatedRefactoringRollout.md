---
title: Scoped Automated Refactoring Rollout
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Scoped Automated Refactoring Rollout

Automated refactoring tools promise to upgrade old code in bulk. In legacy projects the usual result is the opposite: the tool is run across the whole codebase, thousands of files change at once, nobody can review the diff, and the tool is abandoned. A scoped rollout keeps each change small enough to review and trust.

## The pattern

[A post on adopting Rector in legacy PHP][post] recommends starting small: one directory, one language-version jump and a dry run. The changes go into a single pull request that contains only the tool's output. Rule sets that move code to a newer language version are treated as mechanical and safe. Quality and clean-up rule sets are treated as opinions that can change behavior, so they are applied one at a time and only where tests cover the affected code.

Review happens per rule, not per file. The reviewer checks a few representative examples of each rule and accepts or rejects the rule as a whole. Teams can then write narrow custom rules for patterns specific to their project. Finally, the tool runs in the build so that new code does not drift back to old patterns.

## Limits

A syntax-based refactoring tool only understands source code structure. The post lists configuration, templates, SQL inside strings, JavaScript, dynamic calls and framework changes that alter meaning as areas it cannot handle. It recommends pairing the tool with a static analyser such as PHPStan.

## Radar Assessment

The technique sits in Assess, inner position. It is a documented, reusable approach for introducing any automated refactoring tool into an old codebase. [Rector][repo], the tool used in the example, is MIT-licensed, created in 2017 and has about 10.5k stars. There is no first-person production use yet.

## References

[post]: https://timrutte.de/en/blog/rector-in-a-legacy-project/
[repo]: https://github.com/rectorphp/rector
