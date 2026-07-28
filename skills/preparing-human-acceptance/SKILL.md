---
name: preparing-human-acceptance
description: Use after Epic verification and Epic Integration Review declare a product capability ready; prepare a usable environment and concise UI, workflow, and API acceptance scenarios, wait for a person to accept or correct the product, and record the decision.
---

# Preparing Human Acceptance

Human Product Acceptance decides whether the product matches intent. It is not a test or Agent review.

Use [assets/acceptance-report-template.md](assets/acceptance-report-template.md).

1. Confirm Epic verification passed on the current revision.
2. Confirm Epic Integration Review says ready-for-human-acceptance.
3. Provide a working application or API surface, routes, accounts, and data.
4. Present step-by-step scenarios derived from the Human Acceptance Contract.
5. Ask the person to inspect UI, order of use, API semantics, terminology, business behavior, and recovery.
6. Distinguish later-Epic limitations from defects.
7. Wait for accepted, changes-requested, product-decision-required, or paused.
8. Record the decision under acceptance-reports.

On acceptance, the Router synchronizes accepted product behavior and may start the next Epic. On correction, the Router identifies the highest affected stage and invalidates downstream evidence and acceptance as needed.
