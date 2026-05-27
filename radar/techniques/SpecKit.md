---
title: spec-kit
radar_quadrant: Techniques
radar_ring: Assess
radar_position: center
---

# spec-kit

spec-kit is an open-source toolkit developed by GitHub to support Spec-Driven Development (SDD), a workflow in which a plain-English specification document is written and reviewed before any implementation begins. The toolkit provides CLI tooling, document templates, and conventions for linking spec documents to pull requests and tracking their lifecycle alongside the codebase.

## Radar Assessment

spec-kit formalises a practice many teams perform informally: writing out what a feature should do before touching the code. By giving that practice a named workflow and tooling support, it reduces the gap between design intent and implementation, and makes specification artifacts first-class citizens of the repository rather than ephemeral Notion pages or Slack threads.

Placed in Assess because the toolkit is early-stage and adoption patterns outside GitHub itself are not yet established. The underlying principle — write the spec first, code second — is well-proven; the question is whether spec-kit's specific conventions gain traction as a standard. Teams already practising Architecture Decision Records (ADR) will find the philosophy familiar and the tooling a natural complement.

The center position reflects a genuine signal without yet warranting the commitment implied by Trial.
