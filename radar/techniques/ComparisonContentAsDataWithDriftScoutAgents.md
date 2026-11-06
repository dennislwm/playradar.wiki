---
title: Comparison Content as Data with Drift-Scout Agents
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# Comparison Content as Data with Drift-Scout Agents

Comparison pages go stale quickly, because competitors change features, pricing and ownership. Teams hesitate to publish them for that reason, and because promoting a competitor on one's own site feels odd. This technique keeps such pages accurate at low ongoing cost by treating competitor claims as data and using agents to watch for drift.

## The pattern

Per the [PostHog guide][posthog], every competitor's claims are stored in one data file per company, using a shared dictionary of feature keys. The comparison tables are rendered from those files, so a fact is corrected in one place and every page that uses it updates.

## The maintenance loop

A "scout" agent flags drift between competitor pages and the data file. A second scout checks the company's own pages for underselling. The scouts keep memory between runs, report selectively with evidence, and post a Slack digest. A human reviews the findings and opens the fix pull request.

## Fairness rules

The guide advises acknowledging competitors' wins, admitting current gaps, adding a "who should pick them" section, and accepting corrections from competitors, including pull requests.

## Reported results

PostHog reports more than 25,000 signups from comparison pages since 2021, with head-to-head comparisons converting at about 10% against about 2.5% for other blog posts. These figures are the vendor's own and are not independently verified.

## Radar Assessment

The technique sits in Assess, center position. The data-file-plus-scout design is reusable beyond PostHog and keeps a human in the loop on every change. The evidence is one vendor's account and there is no first-person use yet, so it is worth exploring rather than adopting.

## References

[posthog]: https://posthog.com/blog/comparison-content-guide
