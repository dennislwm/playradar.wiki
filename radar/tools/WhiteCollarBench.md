---
title: white-collar-bench
type: tool
created: 2026-11-20
last_updated: 2026-11-20
related: ["[[LLM Evaluation Methodology]]", "[[okf-agent-memory]]"]
sources: ["https://github.com/vivekhaldar/white-collar-bench", "https://github.com/vivekhaldar/white-collar-bench/blob/main/docs/status.md"]
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# white-collar-bench

Much senior knowledge work is keeping track of things: who promised what, which deadline moved, which decision was reversed. People hope AI assistants will take this over, but few tests measure whether an agent can keep an accurate record over weeks. [white-collar-bench][repo] is an Apache-2.0 benchmark that replays one to four weeks of simulated work for one knowledge worker and checks the agent's record and its answers.

The agent keeps its memory as a folder of plain Markdown records for people, organizations, projects, open commitments and a daily log. Each simulated day's inputs are deleted once the day ends, so an early mistake becomes a wrong answer later. Answers are scored across eight question types, including unanswerable questions where the correct response is to abstain. Gold answers are computed from a hidden log of events, which allows new worlds to be generated.

In Track A the agent maintains a correct starting store under a published contract. In Track B it starts empty and designs its own memory. The README reports self-run results on 11 public worlds: DeepSeek V4.1 Flash scored 84.6 on Track A and 67.5 on Track B, and Qwen3.8-27B scored 72.3 and 55.0. The two runs used different benchmark revisions. The [status document][status], updated 2026-11-12, records only the Qwen3.8-27B run, made on 10 to 11 November, so the DeepSeek figures appear in the README alone. Adapters are included for Claude Code, Codex, Docker containers and custom scripts.

The project is at v0.1. The status document says the judge is calibrated but human labels are pending: on 179 rubric decisions the heuristic judge agrees with hand labels at Cohen's kappa 0.87, and the weaker same-item matching was not improved. It lists no released test split and no external submission, and says more agent runs are needed. At the time of review the repository had 0 stars and was created on 2026-11-10.

## Radar Assessment

white-collar-bench is placed in **Assess** at the inner position. It addresses agent memory as an inspectable file store, which relates to memory tools already on the radar. It is very new, its results are self-reported and its judge awaits human-label validation, and there is no first-person use, so the ring is Assess.

## References

[repo]: https://github.com/vivekhaldar/white-collar-bench "vivekhaldar/white-collar-bench on GitHub"
[status]: https://github.com/vivekhaldar/white-collar-bench/blob/main/docs/status.md "white-collar-bench status document"

- [repo]
- [status]
