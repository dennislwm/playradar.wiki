---
title: Code-Rendered Localized Video
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Code-Rendered Localized Video

Short product videos normally need a video editor or a subscription, and each extra language means redoing the edit. This technique, [documented in a blog post][post], defines the video as code so one source produces many versions.

## How it works

- A `frame(t)` function returns an SVG for each moment in time. The sharp library rasterizes each SVG and FFmpeg encodes 375 frames (25 fps for 15 seconds) and adds the soundtrack.
- A coding agent edits the renderer from plain-language requests. Each change is reviewed as a code diff and re-rendered.
- Localization reuses the same scenes and timing with per-language copy, currency, number formats and QR destinations, and fits text to measured widths. The result was 12 versions across 10 languages.
- Automated tests check timing, layout, sort order and invalid values in frames. Export as ProRes 4444 keeps transparent corners.

## Limitations

Translations need human review and layouts need visual checks. The agent's output sometimes looked too busy, so the author's judgment shaped the final design. The workflow assumes comfort with code, and browser MP4s have a background baked in.

## Radar Assessment

Code-Rendered Localized Video sits in Assess, inner position. It treats video like software, with diffs, tests and repeatable builds. The evidence is a single author's account and there is no first-person use, so it is worth exploring rather than trialling.

## References

[post]: https://pertiller.tech/blog/my-video-written-in-code/
