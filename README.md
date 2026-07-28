# Idea to App

Idea to App is an adaptive, sequential workflow for turning a new idea, product feature, or smaller change into reviewed and verified application work. It can also recover unfinished work without creating a separate Continue workflow.

## Evolution Principles

- Keep Skills stable. Extend a capability before adding another Skill.
- Route requests instead of maintaining separate Idea, Feature, Bug, Hotfix, or Continue workflows.
- Treat Continue as context recovery followed by routing.
- Re-evaluate classification at important gates.
- Use the minimum process that preserves quality.
- Execute Tasks sequentially.
- Do not require TDD; require risk-appropriate evidence.
- Do not claim completion without fresh final evidence.

## Stable Capabilities

    using-idea-to-app
    clarifying-requirements
    reviewing-work
    designing-application
    planning-implementation
    implementing-work
    preparing-human-acceptance
    verifying-work

## Routing

The Router inspects repository state, existing workflow state, user intent, behavioral impact, technical impact, uncertainty, and risk. It produces workflow type, resume mode, classification status, starting stage, required and skipped stages, gates, confidence, and concise auditable reasons.

Bug, Hotfix, Refactor, Enhancement, and Maintenance are routing signals, not workflow types.

## Idea

Use when no application exists or the request describes a new product rather than an increment to an existing one.

    PRD
    → Requirement Review
    → Full Design
    → Design Review
    → Epic-based Full Plan
    → Plan Review
    → Sequential Tasks
    → Task Verification and Review
    → Epic Verification and Integration Review
    → Human Product Acceptance
    → Whole-change Code Review
    → Final Verification

## Feature

Use when an existing product gains or materially changes a capability, user flow, business rule, public contract, persistent model, integration, or architectural responsibility.

    Feature Declaration and Spec
    → Existing PRD Impact Analysis
    → Requirement Review
    → Design Delta
    → Design Review
    → Epic / Task Plan
    → Plan Review
    → Sequential Implementation
    → Epic Acceptance
    → Code Review
    → Final Verification

## Change

Use provisionally for work that appears local and does not materially change product behavior. Every Change receives a lightweight change-spec.md and an Impact Review.

    Change Spec
    → Impact Review
    → Confirm Change, Upgrade Feature, Request Clarification, or Block
    → Focused / Inline / Skipped Design
    → Small Plan or Direct Execution Steps
    → Implementation
    → Verification
    → Code Review
    → Final Verification

Code size does not determine classification.

## Continue

Continue is not a Skill or workflow type.

    Recover context
    → Find the last reliable gate
    → Confirm the active work matches the request
    → Resume the current Skill, Task, Review, Verification, or Context Sync
    → Re-route when necessary

## Review and Verification

reviewing-work uses requirement, impact, design, plan, task, epic-integration, and code modes. verifying-work uses task, epic, and final scopes.

Review is technical judgment. Verification gathers fresh evidence. Human Product Acceptance lets a person inspect UI, workflows, APIs, terminology, and product fit.

## Product Context

Change-scoped artifacts describe proposed work. Current context describes delivered reality.

    docs/product/
      product.md
      architecture.md
      data-model.md
      decisions/
      changes/<change-name>/
        prd.md | feature-spec.md | change-spec.md
        technical-design.md | design-delta.md
        implementation-plan.md
        workflow-state.md
        acceptance-reports/
        verification-result.md

Synchronize product behavior after human acceptance, architecture after verified integration, and the data model after verified migration and persistence behavior. Do not postpone all context updates until the end.

## Testing

Routing fixtures cover Idea, Feature, Change, Continue, upgrade, downgrade, blocked requests, and recovery conflicts. End-to-end fixtures validate required and forbidden stages and artifacts. Tests assert structured fields rather than exact natural-language output.
