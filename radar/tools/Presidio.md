---
title: Presidio
type: tool
created: 2026-12-01
last_updated: 2026-12-01
related: []
sources: ["https://github.com/data-privacy-stack/presidio"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# Presidio

Customer records, support tickets, logs and scanned images often carry names, card numbers and other personal data. A team that wants to share or analyse that content first has to find the personal data and hide it.

## What It Is

[Presidio][repo] is an open-source framework that detects and anonymizes personal data, such as card numbers, names, locations and social security numbers. Its recognizers can be built in or custom, using language models, patterns, rules, checksums and surrounding context in multiple languages, and it can connect to external detection models. It runs from Python or PySpark, in Docker or on Kubernetes. A separate module [redacts personal text in images][images], including DICOM medical images.

## Limits

The project [warns][warning] that automated detection cannot guarantee it will find all sensitive information, so other safeguards are still needed.

## Ownership

Presidio [moved from Microsoft ownership to a community-governed project][transition] under the Data Privacy Stack organization, with Microsoft's support. It remains MIT licensed. New Docker images are published to GitHub Container Registry; older images on Microsoft's registry are no longer updated, so existing image references need changing.

## Repository Signals

As of 2026-12-01 the [repository metadata][api] showed 12,136 stars and 353 open issues and pull requests. The repository was created on 2018-05-04, was last pushed on 2026-11-28 and is not archived.

## Radar Assessment

Presidio is placed in **Assess** at the center position. It addresses a common need, preparing content that holds personal data for sharing or processing, and has a long public history. Its recent change of ownership and the stated limit on detection are points to check in a trial. There is no first-person use.

## References

[repo]: https://github.com/data-privacy-stack/presidio "data-privacy-stack/presidio repository"
[images]: https://data-privacy-stack.github.io/presidio/image-redactor "Presidio image redactor documentation"
[warning]: https://github.com/data-privacy-stack/presidio#readme "Presidio README"
[transition]: https://github.com/data-privacy-stack/presidio/blob/main/docs/project_transition.md "Presidio project transition notice"
[api]: https://api.github.com/repos/data-privacy-stack/presidio "GitHub repository metadata"
