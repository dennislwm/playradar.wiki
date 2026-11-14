---
title: aws-emulator
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
---

# aws-emulator

Testing software that talks to AWS normally needs a real AWS account, network access and a bill. aws-emulator is a local emulator of the AWS APIs, so code can be exercised on one machine.

## What It Does

The [repository README][repo] describes a server mode, installed from a Linux package or run as a Docker container on Windows and macOS, with SDK and CLI endpoints pointed at it through environment variables. An embedded mode is available as a Rust dev-dependency. The README states the emulator is for building and testing only, not for production or security testing, and that fidelity scores per service are published with each release.

## Constraints

Building from source needs at least 100 GB of disk and is supported only on Linux. The README states the repository does not take pull requests and that gaps are tracked in an `issues/` directory. Telemetry is on by default. The Releases section was empty when checked, so no version number was visible.

## Project Status

The repository was created on 2026-09-11 and had 7,566 stars and 401 open issues when checked, according to the [GitHub API][api]. The license is CC0-1.0, with the `vendor/` directory under Apache-2.0.

## Related Radar Entries

- [[AWSBestPracticesSkill]]: a catalog of AWS best practices packaged as an agent skill.

## Radar Assessment

aws-emulator is placed in Assess at inner position. It removes the cost and risk of testing against live AWS, and its source is an AWS organization account. The project is two months old, fidelity per service is unverified here, and there is no first-person use, so the ring is Assess.

## References

[repo]: https://github.com/aws/aws-emulator
[api]: https://api.github.com/repos/aws/aws-emulator
