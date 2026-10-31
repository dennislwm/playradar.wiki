---
title: overtone-captions
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# overtone-captions

Captions are usually cut once, for one screen, by filling each line up to a character limit. A layout that works for a wide video often fails on a vertical phone video. Lines end on weak words such as "the" or "of", and two speakers can share one caption. [overtone-captions][repo] is an open-source, MIT-licensed project from Lont that cuts captions for each screen shape, such as 16:9 and 9:16, from a single file.

## What it includes

- A CLI, `overtone-captions`, that transcribes audio or video, re-cuts existing SRT or WebVTT subtitles, burns captions in, and exports files.
- A Video.js plugin, `videojs-overtone`, that shows the cut that fits the player, with five style packs.
- A format package, `overtone-format`, that defines the `.overtone.json` format, its schema, a validator, and WebVTT and SRT exporters.

## How it works

Several speech engines listen to the audio. One provides the text and another provides word timing and speaker labels, and where they disagree a model re-checks the snippet. An LLM then fixes misheard words, names and terms, labels speakers and marks key words, and flags uncertain edits for a person to review. Each word is stored once with its time and speaker, and a versioned rule set builds a separate cut for each aspect ratio. The LLM never sets timestamps.

## Reported results

In three English clips, 0.3% of the project's line breaks fell after weak words, against 28.8% for fill-to-limit cutting. The project reports a cost of about $0.023 to $0.025 per audio minute. These are the authors' own small tests.

## Constraints

- Full line-cutting rules exist only for English and Dutch.
- There is no translation, no sound tags and no GUI editor, and media is limited to 2 hours.
- GitHub shows 47 stars, 0 open issues and a creation date of 2026-10-28 ([GitHub API][api]).

## Radar Assessment

overtone-captions sits in Tools, Assess, inner. It addresses a visible quality problem in short vertical video and keeps the LLM away from timing. It relates to [[capcut-cli]] and [[VideoAgent]]. It stays in Assess because the project is days old, the benchmark is small, and there is no first-person use.

## References

[repo]: https://github.com/lonthq/overtone-captions
[api]: https://api.github.com/repos/lonthq/overtone-captions
