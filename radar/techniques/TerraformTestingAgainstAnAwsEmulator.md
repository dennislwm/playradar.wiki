---
title: Terraform Testing Against an AWS Emulator
type: technique
created: 2026-11-26
last_updated: 2026-11-26
related: ["[[aws-emulator]]", "[[Terraform Testing]]"]
sources: ["https://notes.hatedabamboo.me/terraform-tests-with-aws-emulator/"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Terraform Testing Against an AWS Emulator

Terraform's plan step cannot catch every error. Some mistakes only appear when the cloud API rejects a request, and finding them by applying to real AWS costs time and money.

## The Technique

A [blog post by Kirill Solovei][post], dated 2026-11-12, runs Terraform against AWS Emulator before real AWS. The emulator runs locally or in CI as a binary or a Docker container. The AWS provider block points at it with the insecure flag, path-style S3, several skip flags and per-service endpoints. The workflow is plan, then apply against the emulator, then apply to real AWS.

## Reported Example

The example stack of 15 resources applied successfully against the emulator, and a CI run took 1 minute 25 seconds. A deliberately invalid DynamoDB table name passed plan but failed on apply with a ValidationException, which is the class of error the author wants to catch early.

## Limits

The author lists several limits. The emulator cannot effectively emulate IAM policies or permission checks. Some calls return 501 NotImplemented. State is held in memory and lost on restart. Container logs do not show incoming requests. Telemetry is on by default. The emulator had been live for one day when the post was written.

## Radar Assessment

Terraform Testing Against an AWS Emulator is placed in **Assess** at the inner position. It adds an emulator stage between plan and a real apply. The evidence is one post about a one-day-old emulator, and there is no first-person use, so the ring is Assess. Related blips are [[aws-emulator]] and [[Terraform Testing]].

## References

[post]: https://notes.hatedabamboo.me/terraform-tests-with-aws-emulator/ "Testing Terraform with AWS Emulator, Kirill Solovei"

- [post]
