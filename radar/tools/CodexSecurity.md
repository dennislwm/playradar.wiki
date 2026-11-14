---
title: codex-security
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# codex-security

Finding security flaws in a codebase is slow, and triage of the findings is slower. codex-security is a command line tool and TypeScript SDK from OpenAI that scans a repository, checks whether each finding is real, and proposes a fix.

## What It Does

The [repository README][repo] describes scanning selected paths or Git diffs, validating and patching findings, and drafting a SECURITY.md. Results export as SARIF, JSON or CSV. A GitHub Action and a Codex plugin are included. Scans can run on OpenAI, Amazon Bedrock, OpenRouter, Fireworks AI or Cheaper Inference. The README notes that some cybersecurity requests need "Trusted Access for Cyber".

## Constraints

The README requires Node.js 22.13 or later within 22.x, 24.x or 26.x, plus Python 3.10 or later. The local `serve` dashboard has been removed. No release version was visible on the repository page when checked.

## Project Status

The repository was created on 2026-07-13 under the Apache-2.0 license and had 13,324 stars and 172 open issues when checked, according to the [GitHub API][api].

## Related Radar Entries

- [[CodexPluginCc]]: running Codex tasks and reviews from inside Claude Code.
- [[CloudflareSecurityAuditSkill]]: an agent skill for security audits.

## Radar Assessment

codex-security is placed in Assess at inner position. It targets a costly manual task, is open source, and has strong community adoption. External adoption does not count as first-person use, and there is no confirmed use in the wiki owner's own pipeline, so the ring is Assess.

## References

[repo]: https://github.com/openai/codex-security
[api]: https://api.github.com/repos/openai/codex-security
