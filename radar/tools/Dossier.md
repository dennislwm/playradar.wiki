---
title: Dossier
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# Dossier

Job applications involve repeated work: rewriting a resume and cover letter for each posting, tracking where each application stands, and avoiding claims that are not true. [Dossier][dossier] is a free, self-hosted job search app for one person that handles these in one place, with data kept in the user's own PostgreSQL database.

## What it does

- The user enters career history once: experience, skills, projects, education and publications.
- The user pastes a posting or searches job boards (JSearch, Adzuna, FreeHire). Dossier extracts the requirements and scores how well the profile matches.
- It drafts a resume and cover letter using only facts in the profile. Requirements the profile does not cover are flagged as gaps rather than filled in.
- Drafts can be refined through chat, direct edits or regeneration, with undo and version revert.
- Documents export as PDF or go out by email, optionally through Gmail. Applications are tracked on a board, in a table or on a dashboard from draft to offer.

## Models and privacy

The user chooses the model. A local one through Ollama or LM Studio keeps data on the user's hardware. A hosted one (any OpenAI-compatible API, Anthropic or Mistral) sends the content it processes to that provider.

## Constraints

- AGPL-3.0 license, single user, desktop-only, English interface, and one instance per database.
- Runs through Docker Compose with PostgreSQL.
- GitHub shows 3424 stars, 7 open issues and a creation date of 2026-10-03 ([repository][api]).

## Radar Assessment

Dossier sits in Tools, Assess, inner. Its facts-only drafting with explicit gap flags is a useful guard against invented experience in AI-written documents. It stays in Assess because the project is weeks old and there is no first-person use.

## References

[dossier]: https://github.com/AienTech/dossier
[api]: https://api.github.com/repos/AienTech/dossier
