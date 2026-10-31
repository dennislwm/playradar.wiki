---
title: Security Domain Partitioning
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Security Domain Partitioning

When every activity runs on one system, a compromise in one place can reach work email, keys, banking and passwords. Security Domain Partitioning splits a digital life into isolated domains, so a break-in to one domain does not give access to the others. The pattern is described in a [2011 post by Joanna Rutkowska][post] using Qubes OS, where each domain is a lightweight virtual machine with its own network rules.

## The practice

- Divide activities into domains such as work (access only to the work mail server), personal, banking, shopping and work-admin. Keep work-admin and work-blog apart, so a compromise of one does not give access to the other.
- Label trust with window colors, from red for untrusted to black for most trusted.
- Use a disposable red domain for general browsing. It is never backed up and can be recreated quickly.
- Keep passwords and master keys in a vault domain that has no network access.

## Data flow between domains

Most transfers move from more trusted to less trusted domains. Upward transfers are harder to secure, because a booby-trapped image or clipboard payload can pass malicious content to a more trusted domain. Physical transfers by USB stick or disc are risky too, because the target must parse untrusted device and filesystem data. The post proposes a simple, carefully written unpacking utility for file transfers, and trusted converters written in safe languages as a future mitigation. Until then, risky upward transfers are the user's responsibility.

## Limits stated by the source

The author calls the scheme sophisticated, says most users need something simpler, and names home and small-business users as the hardest audience to serve.

## Radar Assessment

Security Domain Partitioning sits in Techniques, Assess, inner. It is a long-standing pattern that relates to [[Docker Security Hardening]] and [[Apple Native Containers]]. It stays in Assess because the source is a 2011 design post, and there is no first-person use.

## References

[post]: https://blog.invisiblethings.org/2011/03/13/partitioning-my-digital-life-into.html
