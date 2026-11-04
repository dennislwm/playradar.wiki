---
title: humanizer
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# humanizer

Text written by language models often reads as machine-made. Common tells include inflated claims of significance, dramatic one-line closers, lists of three, heavy bolding and leftover chatbot wrapper text. humanizer is an agent skill that rewrites such text so it reads as if a person wrote it, without changing what it says.

## What it does

The [humanizer repository][repo] describes a skill that checks text against 26 patterns taken from the [Wikipedia guide on signs of AI writing][guide]. It drafts a rewrite, critiques the draft and produces a final version. It does not add facts that the source text lacks.

## Support

It installs as a Claude Code plugin on version 2.1.142 or newer. It also works in Codex, in Claude.ai and Claude Desktop through a ZIP upload, and in other agents that the Skills CLI supports.

## Caveats

The author's 16-of-16 blind-test result is self-reported. The skill aims to help human readers, not to evade AI detectors, and detectors still flag most of its output. Several patterns count only when multiple tells appear together.

## Radar Assessment

humanizer sits in Assess, center position. It is MIT-licensed, was created on 2026-01-18 and has about 64.6k stars, 103 commits and 14 open issues. The quadrant was a near split between Tools and Techniques, and it is placed under Tools as a packaged skill. There is no first-person production use yet.

## References

[repo]: https://github.com/blader/humanizer
[guide]: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
