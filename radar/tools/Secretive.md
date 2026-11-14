---
title: secretive
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# secretive

An SSH private key stored as a file on disk can be copied by malware or a careless backup. secretive keeps the key inside the Mac's Secure Enclave, where it cannot leave the machine.

## What It Does

The [repository README][repo] states that keys held in the Secure Enclave cannot be exported by design. Keys can require Touch ID or Apple Watch approval, and the app notifies the user on each key access. Macs without a Secure Enclave can use smart cards such as a YubiKey. Installation is by direct download from Releases or `brew install secretive`. The README states that builds are attested with GitHub Artifact Attestation from version 3.0 onward.

## Constraints

The tool runs on macOS only. Keys are bound to one machine, so moving to a new Mac means generating and registering new keys.

## Project Status

The repository was created on 2020-02-19 under the MIT license and had 9,397 stars and 191 open issues when checked, according to the [GitHub API][api].

## Radar Assessment

secretive is placed in Assess at inner position. It is a focused tool with a long history and a clear security benefit. There is no confirmed first-person use in the wiki owner's own setup, so the ring is Assess.

## References

[repo]: https://github.com/maxgoedjen/secretive
[api]: https://api.github.com/repos/maxgoedjen/secretive
