---
title: ADRs4AI
radar_quadrant: Tools
radar_ring: Assess
radar_position: center
---

# ADRs4AI

Working with AI assistants produces good thinking that disappears when the session ends. The reasoning behind a decision is lost, so the next session starts cold. ADRs4AI is a method and toolset that keeps that reasoning in the repository so work can resume and decisions compound.

## How it works

In [ADRs4AI][site], the user dumps their thinking into a "seed" and the AI turns it into architecture decision records that keep the user's own words, the options, the reasoning and the open questions. Each open question carries the AI's options, a recommendation, a rationale, a confidence level and what would prove it wrong. The user then accepts, overrides or answers in their own words.

## Components

- A repository template with ADR and seed templates, directives, an inbox protocol and task-runner recipes, adoptable whole or feature by feature.
- A VS Code extension with tree views of open questions, diagnostics for malformed records, deep links and an MCP server so agents can query the record. It is also on Open VSX.
- An iOS client for reviewing open questions on a phone and accepting recommendations with one tap, which commits the answers to the repository.

## Origin

The project is by Jeremie Lumbroso, built in the open through daily practice, with academic papers carrying DOIs. A multi-agent "crew" setup is described as an optional next step. Pricing is not stated.

## Radar Assessment

ADRs4AI sits in Assess, center position. It addresses a real gap, the loss of decision context between AI sessions, and overlaps with this wiki's own ADR practice. There is no first-person use yet, and maturity is early, so it is worth exploring rather than adopting.

## References

[site]: https://adrs.systems/
