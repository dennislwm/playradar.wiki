---
title: External Sandboxes for Coding Agents
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
created: 2026-11-21
last_updated: 2026-11-21
related: []
---

# External Sandboxes for Coding Agents

Coding agents run shell commands on a developer's machine. A mistaken or manipulated command can read private files, delete work or send secrets elsewhere. Asking the model to behave is a weak defence, because the model's own judgment is the thing at risk. External sandboxes move the protection outside the model.

## What It Is

The agent itself keeps running on the developer's computer. Its shell commands, however, run inside a separate Linux environment that sees only the folders the developer mounts and the hosts the developer allows. The [Prime Radiant announcement][blog] describes support for Claude Code, Codex and Pi. A proxy applies the allow-list and swaps real API keys for stand-ins, so the secrets never enter the sandbox.

The post describes three prototypes that differ in how the Linux environment is built: a WebAssembly one, one based on Apple's container tooling and one based on QEMU. A [shared repository][repo] holds the protocol specification and a conformance tool, so each prototype can be checked against the same rules.

## Maturity Signals

The post calls the prototypes experimental and says they have not been audited for sensitive workloads. It reports that the Codex integration was tested against one Codex CLI version only. The repository was created on 2026-10-09, has 41 stars, one open issue and an Apache-2.0 license.

## Radar Assessment

External Sandboxes for Coding Agents sits at Tools, Assess, center. The problem is real and the design keeps secrets out of the agent's reach. The work is a few weeks old, explicitly experimental and unaudited, and there is no first-person production use. Trial would need a confirmed run of one prototype in the user's own agent workflow.

## References

[blog]: https://blog.primeradiant.com/external-sandboxes-for-coding-agents/
[repo]: https://github.com/prime-radiant-inc/external-sandbox
