---
title: CI Cost Reduction by Test Gating
type: technique
created: 2026-11-20
last_updated: 2026-11-20
related: []
sources: ["https://vincent.build/openclaw-ci-cost-reduction/"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# CI Cost Reduction by Test Gating

Continuous integration bills grow with every pull request, and buying faster machines treats the symptom. [Vincent Koc, a maintainer of the OpenClaw project, describes how the project cut CI cost][post] by making each test justify its run before spending compute on it. His stated principle is to make every test earn its place before buying it a faster machine.

The post reports weekly runner-hours on GitHub Actions falling from 158,546 in the week of 17 to 23 September to 21,395 in the week of 6 to 13 November, a drop of 86.5 percent. Estimated compute value fell 95.5 percent at published prices. The runners were from Blacksmith. The measures described include gating checks in stages, skipping jobs early, selecting tests deterministically with a recorded reason, tuning Vitest isolation settings, and sharding and balancing the remaining work.

The author states that the savings cannot be attributed to any single change, that the workload also changed during the period, and that an improvement in time from pull request to merge is not yet established. The post is a single maintainer's account of one large project, not an independent audit. Only the opening portion of the roughly 541,000-character page was read in full for this article, so detailed claims beyond the figures above are not repeated.

## Radar Assessment

CI Cost Reduction by Test Gating is placed in **Assess** at the center position. The approach of gating and selecting tests before scaling hardware is reusable for any team paying for CI. The evidence is one post with caveats from its own author and no first-person use, so the ring is Assess.

## References

[post]: https://vincent.build/openclaw-ci-cost-reduction/ "Making OpenClaw CI faster and 95% cheaper, Vincent Koc"

- [post]
