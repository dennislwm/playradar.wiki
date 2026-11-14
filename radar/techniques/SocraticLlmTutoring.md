---
title: Socratic LLM Tutoring
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Socratic LLM Tutoring

A one-shot AI explanation is easy to read and easy to forget. Socratic LLM tutoring instructs an assistant to teach by questioning instead: it measures what the learner knows, asks one question at a time, and returns to old material later. The pattern is published as a skill file in the [Jane Street agent_skills repository][repo], where its README describes the skill as turning an LLM into a strict personal tutor.

## The Pattern

The skill runs only when the user explicitly asks to be taught, quizzed or drilled. Single "what is X" questions are not handled by it. A session has these parts:

- A diagnostic of 3 to 5 questions to find the starting point.
- A skill map with levels 0 to 5.
- A loop that asks one question at a time.
- Spaced review of earlier material.
- A final assessment.

The learner can ask to see progress, save state, or resume from saved state, which lets a study session continue across days.

## Use

The README says a coding agent that supports the `SKILL.md` format needs the skill directory copied into its skills folder. A plain chatbot needs the file body pasted into the chat or a system prompt.

## Constraints

The repository holds one skill and showed 2 commits and no releases when checked. The page does not show commit dates. The skill makes no published claim about learning outcomes, and there is no first-person evidence here that it improves retention. The repository was created on 2026-11-03 under the MIT license and had 8,386 stars when checked, according to the [GitHub API][api].

## Related Radar Entries

- [[NietzschianDebugger]]: a debugger that withholds fixes and asks Socratic questions.
- [[BuildingSkillsForClaude]]: the methodology for packaging behavior as a `SKILL.md`.

## Radar Assessment

Socratic LLM Tutoring is placed in Assess at inner position. The pattern is simple, portable and free, and it applies a well-known teaching method to a chat assistant. The evidence is one short prompt file in a new repository, with no outcome data and no first-person use, so the ring is Assess.

## References

[repo]: https://github.com/janestreet/agent_skills/
[api]: https://api.github.com/repos/janestreet/agent_skills
