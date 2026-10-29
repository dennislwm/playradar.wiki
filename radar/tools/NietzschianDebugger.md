---
title: Nietzschian Debugger
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# Nietzschian Debugger

AI debuggers usually hand over a fix, so the developer never examines the assumption that caused the bug. [Nietzschian Debugger][repo] is a command-line tool that withholds answers and asks questions instead, so the developer finds the root cause personally.

## How it works

- The `debug` command runs an interactive session that adapts its questioning each turn through three lenses: Socrates when the user is confused, Nietzsche when the user avoids an assumption, and Zarathustra when the user is defeated. It can read referenced files or the current `git diff`.
- The `predict` command asks the user to state what a function returns, then runs the code in a separate process with a timeout to check the answer.
- The `roast` command gives a short, humorous critique of a file, `share` exports a session as Markdown, and `demo` runs a scripted session that needs no API key.
- Sessions are stored locally in `.nietzschian/sessions/`.

## Setup and models

Installation is `pip install nietzschian-debugger` and Python 3.10 or later is required. Claude is the default model and needs an `ANTHROPIC_API_KEY`. OpenAI-compatible hosted models and local models through Ollama or LM Studio are also supported. The README states that the "never give answers" behavior is strongest on Claude and that smaller local models leak more.

## Maturity

The project is MIT licensed, was [created on 2026-02-24][api], has about 498 stars and one open issue. It is published on PyPI with a test suite and changelog. No GitHub Releases or dependents are listed, so adoption is still early.

## Radar Assessment

Nietzschian Debugger sits in Assess, inner position. It reverses the usual AI-assistant contract to build the developer's own debugging skill, which is a distinct idea from fix-generating tools. There is no first-person production use and adoption is early, so it is worth exploring rather than trialling.

## References

[repo]: https://github.com/DilawarShafiq/nietzschian-debugger
[api]: https://api.github.com/repos/DilawarShafiq/nietzschian-debugger
