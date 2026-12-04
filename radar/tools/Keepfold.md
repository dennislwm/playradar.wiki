---
title: keepfold
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# keepfold

People who use several AI apps repeat themselves, because what one app learns is unknown to the next. keepfold keeps one shared memory on the user's own computer, so that context follows the person from app to app.

## What It Does

Memory is stored as plain Markdown notes in a folder the user picks, which Claude, Cursor, Codex, Gemini CLI and other apps supporting the Model Context Protocol can [read and add to][readme]. The notes stay readable and editable without keepfold. Each chat's changes are recorded separately, so an unwanted change can be undone. Past conversations and documents can be imported, and questions can be answered from the notes with sources shown. Open-ended answers need a locally installed AI model.

## Privacy

The project states that it has no account and no telemetry, and that cloud model use is off by default. Content handed to a connected cloud AI app still reaches that app's provider.

## Limits

The software is labelled beta. The Windows installer is not code-signed and the macOS app is not notarized. Search quality figures are the author's own measurements on a single laptop. An open issue [asks for testing on macOS and Linux][issue2].

## Maturity Signals

The repository was [created on 2026-11-18][api] under the MIT licence. At review it had 3 stars, 1 fork and 3 open issues, with [version 0.8.0][release] released on 2026-11-29.

## Related

[[VaultCortex]] and [[OkfAgentMemory]] also give AI agents persistent memory held in files the user controls.

## Radar Assessment

keepfold is placed in Assess within Tools, at the outer edge. It addresses a common problem and keeps data in a portable form. The project is only weeks old, shows little outside adoption, and has no confirmed first-person use.

## References

[readme]: https://github.com/alenissacsam-2/keepfold
[issue2]: https://github.com/alenissacsam-2/keepfold/issues/2
[api]: https://api.github.com/repos/alenissacsam-2/keepfold
[release]: https://github.com/alenissacsam-2/keepfold/releases/tag/v0.8.0
