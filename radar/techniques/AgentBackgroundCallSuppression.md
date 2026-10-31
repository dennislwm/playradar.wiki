---
title: Agent Background Call Suppression
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Agent Background Call Suppression

Teams that pay per token for a coding agent usually look at the prompts they type. Some of the spend comes from calls they never see. Claude Code, for example, sends each background agent's full transcript to a model about every 30 seconds to write a three-to-five word status line for the agents panel, and the feature has been on by default since version 2.1.232 ([gist][gist]). Agent Background Call Suppression is the practice of measuring that hidden spend by source and switching off the calls that do not serve the task.

## The practice

- Break request volume and cost down by query source with OpenTelemetry, so hidden calls appear as their own line.
- Intercept only the matching calls. The gist wraps the global `setTimeout` in a Bun `--preload` script and returns an inert timer when the callback text contains a summarizer marker. Other timers are untouched.
- Keep a pass-through mode (`CC_AGENT_SUMMARY_MODE=pass`) that loads the hook without suppressing anything, so a before and after comparison is possible.
- Re-run the verification after every agent update, because the markers can change.

## What the source reports

The author's analysis reported that background summary requests were 16.4% of spend and about 19.7% of API requests. In controlled Linux runs, a subagent task produced about five summary calls without the hook and none with it. A GitHub issue collects independent measurements of 18% to 26%, and one commenter's replay estimate was closer to 8%. These are per-request estimates, not invoiced costs ([gist][gist]).

## Constraints

- The savings figure depends on the workload.
- A commenter argued that summaries can feed into later context, so disabling them is not purely cosmetic.
- The script can stop working silently after an update, and a broken preload path can stop the agent from starting.
- Windows needed a fix, and the desktop app and Cowork behavior are not verified.
- The project is unofficial and MIT-licensed.

## Radar Assessment

Agent Background Call Suppression sits in Techniques, Assess, inner. It names a general habit, auditing an agent's hidden calls, and the gist is one worked example. It stays in Assess because there is no first-person production use, the measured savings range widely, and the mechanism depends on internals that a vendor release could change or replace with an official setting.

## References

[gist]: https://gist.github.com/flamerix-ai/c3905705cc4205e5de3011fa2e74efce
