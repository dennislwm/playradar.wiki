---
title: macbook-24x7-agents
radar_quadrant: Tools
radar_ring: Assess
radar_position: outer
---

# macbook-24x7-agents

A MacBook goes to sleep when its lid closes, which stops any AI agent working on it.

## What It Does

[macbook-24x7-agents][repo] uses macOS power settings to keep the machine running with the lid closed and the screen off. It can mute sound, and an uninstall script reverses the changes.

## Limits

It needs administrator rights and disables lid-close sleep, so heat and battery drain need watching.

## Maturity Signals

MIT, [created in July 2026][api], 2 stars at review.

## Radar Assessment

Placed in Assess, outer position, within Tools. A small, narrow fix with little adoption. No confirmed first-person use.

## References

[repo]: https://github.com/apoorvdarshan/macbook-24x7-agents
[api]: https://api.github.com/repos/apoorvdarshan/macbook-24x7-agents
