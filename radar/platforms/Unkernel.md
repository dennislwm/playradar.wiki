---
title: unkernel
radar_quadrant: Platforms
radar_ring: Assess
radar_position: outer
---

# unkernel

Trying a Linux tool usually means setting up a virtual machine, a container runtime or a remote server. unkernel provides a Linux machine inside a browser tab, with [nothing to install and no server][readme], including a shell, a package manager, a persistent disk and internet access. It is a [real Linux kernel compiled to WebAssembly][repo]; only user programs are emulated, so unmodified arm64 Alpine and Debian packages run as they are. It can also [run from the terminal][cli] with `npx unkernel`, and a [JavaScript SDK][sdk] lets products embed it.

It needs a [recent browser][browsers]: Chrome or Edge 137, Firefox 153, Safari 27 or iOS 27, or later. Pure computation remains [well behind native speed][bench]. [Known limits][limits] include no IPv6 and, apart from Tailscale connections, no ordinary inbound network connections.

## Radar Assessment

unkernel is in Assess at the outer position. It offers a way to give users or AI agents a disposable Linux environment without running servers. The outer position reflects its age: the repository was [created in November 2026][repo2]. The kernel is [GPL-2.0-or-later, while the SDK and web page are MIT][license], which matters to teams planning to ship it inside a product. No first-person production use is confirmed.

## References

[readme]: https://github.com/pithings/unkernel#readme
[repo]: https://github.com/pithings/unkernel
[cli]: https://github.com/pithings/unkernel#-run-it-from-the-terminal
[sdk]: https://github.com/pithings/unkernel#-use-it-from-javascript
[browsers]: https://github.com/pithings/unkernel#-try-it-in-the-browser
[bench]: https://github.com/pithings/unkernel#-benchmarks
[limits]: https://github.com/pithings/unkernel#-known-limits
[repo2]: https://api.github.com/repos/pithings/unkernel
[license]: https://github.com/pithings/unkernel/blob/main/LICENSE
