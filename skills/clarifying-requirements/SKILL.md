---
name: clarifying-requirements
description: Use after routing when an Idea, Feature, or Change needs enough confirmed product information to create its requirement artifact; ask focused questions and produce a PRD, Feature Spec with existing-PRD impact, or mandatory lightweight Change Spec.
---

# Clarifying Requirements

Accept workflow type, repository state, and existing product context from the Router.

1. Ask one focused question at a time.
2. Clarify current behavior, desired behavior, users, flows, rules, scope, constraints, errors, compatibility, and acceptance.
3. Do not judge commercial value or make hidden product decisions.
4. When artifacts conflict, return the conflict to the Router for human decision.
5. Preserve collected information during Change/Feature reclassification.
6. Write the corresponding artifact using the matching template:
   - Idea → [assets/prd-template.md](assets/prd-template.md)
   - Feature → [assets/feature-spec-template.md](assets/feature-spec-template.md)
   - Change → [assets/change-spec-template.md](assets/change-spec-template.md)
7. Ask the user to confirm the artifact before requirement review.

Every Change creates change-spec.md, even when only a few lines are needed. It must record why, what changes, constraints, acceptance, and regression concerns.

Feature work must declare the feature and analyze impact on current PRD requirements as unchanged, extended, overridden, deprecated, new, or conflicting.
