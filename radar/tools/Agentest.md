---
title: agentest
type: tool
created: 2026-11-17
last_updated: 2026-11-17
related: ["[[agenttrace]]", "[[OpenTelemetry Collector]]", "[[LLM Evaluation Methodology]]", "[[Agentic Test Pyramid]]"]
sources: ["https://github.com/srpadmanabhuni/agentest"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# agentest

An AI agent can report "done" without having done the work. [agentest][repo] is a Python command-line tool that checks recorded agent traces against 130 fixed rules, offline and with no language model as judge, so the same trace always gives the same verdict. It targets false success claims, actions taken before verification, instructions injected through documents, disallowed tool calls and unmasked personal data.

It reads OpenTelemetry GenAI traces, with an optional A2A AgentCard and MCP tool list. Output can be JUnit or SARIF, and a `--strict` flag turns it into a CI gate. The 130 checks are the 110 of a published Hugging Face checklist plus 20 repository extensions. A check with no evidence in the trace reports `n/a`, not a pass.

## Radar Assessment

agentest is placed in **Assess** at the center position. The repository is Apache-2.0 licensed, had 12 stars and 10 forks on 2026-11-17, lists releases up to v3.3.2, and states a launch date of 15 Nov 2026. The PyPI package is pending, so install is from GitHub. The README is promotional and its awards are self-reported. There is no first-person use, so the ring is Assess.

## References

[repo]: https://github.com/srpadmanabhuni/agentest "srpadmanabhuni/agentest on GitHub"

- [repo]
