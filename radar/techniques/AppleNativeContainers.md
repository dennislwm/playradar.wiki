---
title: Apple Native Containers
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Apple Native Containers

Mac developers need a way to run the Linux containers their software ships in. Apple Native Containers is the technique of doing this with Apple's own [`container` tool][repo], which runs [Linux containers as lightweight virtual machines][readme] on a Mac. It works with standard OCI images, so images can be pulled from and pushed to existing registries.

It requires an [Apple silicon Mac and is designed for macOS 26 or later][reqs]; older versions are not supported. It is installed with a [signed installer package][install].

## Radar Assessment

Apple Native Containers is in Assess at the inner position. It is a first-party, [Apache-2.0 licensed][license] option that Mac developers on macOS 26 can evaluate for local development. The project is [under active development][status]: command-line compatibility is generally kept within a major release, but experimental features such as clusters may change. No first-person production use is confirmed.

## References

[repo]: https://github.com/apple/container
[readme]: https://github.com/apple/container#readme
[reqs]: https://github.com/apple/container#requirements
[install]: https://github.com/apple/container#initial-install
[license]: https://github.com/apple/container/blob/main/LICENSE
[status]: https://github.com/apple/container#project-status
