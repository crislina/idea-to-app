---
name: designing-application
description: Use when routing or review requires technical design; create a Full Design for a new system, Design Delta for a Feature, Focused Design for a bounded technical change, or concise Inline Design, while allowing design to be skipped only when no design decision exists.
---

# Designing the Application

Read the approved requirement artifact, current product context, relevant decisions, and requested design mode.

Use:

- Full Design for a new system or whole-architecture change.
- Design Delta for Feature changes to an existing system.
- Focused Design for a bounded technical concern.
- Inline Design for a simple choice that fits in the Change Spec.
- Skipped Design only when implementation requires no meaningful technical decision.

Use [assets/full-design-template.md](assets/full-design-template.md), [assets/design-delta-template.md](assets/design-delta-template.md), or [assets/focused-design-template.md](assets/focused-design-template.md).

Define boundaries, responsibilities, interfaces, state/data effects, permissions, compatibility, error handling, migration, and verification strategy at the level required by the mode.

Do not write planned architecture or schema as current delivered fact. Return product conflicts to the Router for human decision.

After producing Full, Delta, or Focused Design, invoke reviewing-work with design mode. Inline Design is reviewed with its Change Spec or Plan.
