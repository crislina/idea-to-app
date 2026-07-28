# Routing Rules

## Inspection order

1. Repository state
2. Existing workflow state
3. User intent
4. Behavioral impact
5. Technical impact
6. Uncertainty
7. Risk

Inspect application code, docs/product, active requirement/design/plan/state, incomplete Tasks, review reports, verification evidence, working-tree changes, and recent commits.

## Classification

Choose Idea when no real application exists and the request describes a new product that cannot reasonably be an increment to an existing product.

Choose Feature when work adds or materially changes a user capability, user flow, business rule, public API or integration contract, persistent model, external integration, multiple core modules, or architectural responsibility.

Choose provisional Change for local work that does not appear to materially alter product capability or major behavior. Every Change requires a Change Spec and Impact Review.

Code size is not a classifier.

## Decisions

Change decisions: approved, upgrade, clarification-required, blocked.

Feature decisions: approved, downgrade, clarification-required, blocked.

Blocked stops execution and requires human intervention.

## Design to plan mapping

- Full Design → Epic-based Full Plan
- Design Delta → Epic / Task Plan
- Focused Design → Small Plan
- Inline Design → Small Plan or Direct Execution Steps
- Skipped Design → Direct Execution Steps

Formal Plan may be skipped. Execution intent never is.

## Continuous routing gates

Re-route after requirement review, impact review, design review, plan review, operational batch checkpoints, Task review, Epic acceptance, code review, final verification, and human correction.

## Route output

Return concise auditable reasons, not hidden chain-of-thought:

    workflow_type: idea | feature | change
    resume_mode: true | false
    classification_status: provisional | confirmed | upgraded | downgraded
    previous_workflow_type: null | idea | feature | change
    starting_stage: <allowed-stage>
    required_stages: []
    conditional_stages: []
    skipped_stages: []
    required_gates: []
    route_confidence: high | medium | low
    reasoning_summary: []
