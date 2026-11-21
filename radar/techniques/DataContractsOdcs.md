---
title: Data Contracts (ODCS)
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
created: 2026-11-21
last_updated: 2026-11-21
related: ["[[DataContractsScraping]]"]
---

# Data Contracts (ODCS)

A team that wants to build on a shared dataset has to guess whether its structure will stay stable, what the columns mean, how fresh the data is and whether the use is permitted. When the owner changes something, downstream work breaks without warning. A data contract is a written promise from the dataset's owner that answers these questions in a form a machine can check.

## What It Is

The [Fowler article][article] describes a contract as a versioned, machine-readable file published by the data provider. It covers structure, quality rules, freshness promises, ownership, terms of use and connection details. The article builds every example on the [Open Data Contract Standard][odcs], currently version 3.2, which the article says is governed by the Bitol project at the Linux Foundation and rated Adopt on the Thoughtworks Radar.

The article argues the practice matters more with AI agents. Agents treat every value as true, so unclear or untrusted data produces confident wrong answers. A contract gives an agent explicit facts about the data, and version 3.2 of the standard adds a section written for agents.

The article advises starting where teams hand data to each other, not covering all company data at once. It also notes that contracts cost effort to keep current.

## Relationship to Existing Blips

The existing Data Contracts for Scraping Pipelines blip applies the same idea inside one project, using a validation library at the scraper output. This blip covers the provider-published, cross-team form.

## Radar Assessment

Data Contracts (ODCS) sits at Techniques, Assess, center. The standard's Adopt rating on a third-party radar and its repository (1,238 stars, Apache-2.0) show maturity, but they do not count as first-person use. Trial would need one dataset in the user's own pipeline with a contract that catches a real breaking change.

## References

[article]: https://martinfowler.com/articles/data-contracts.html
[odcs]: https://github.com/bitol-io/open-data-contract-standard
