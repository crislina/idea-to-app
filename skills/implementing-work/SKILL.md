---
name: implementing-work
description: Use when approved execution intent exists for an Idea, Feature, or confirmed Change; implement one Task at a time, honor dependency and scope boundaries, maintain resumable progress, pause at controlled checkpoints, and never run Tasks in parallel by default.
---

# Implementing Work

Accept an approved formal plan, Small Plan, or Direct Execution Steps. Use [assets/execution-state-template.md](assets/execution-state-template.md) to create or resume state.

For each Task:

1. Confirm dependencies, approved interfaces, scope, risk, and verification contract.
2. Mark the Task implementing.
3. Implement only the current Task.
4. Invoke verifying-work with task scope.
5. If verification passes, invoke reviewing-work with task mode when required.
6. Resolve blocking findings before the next Task.
7. Update progress and context-sync obligations.

Pause before the next Task when maximum batch size is reached, high-risk work completes, a milestone is reached, artifacts conflict, the user corrects work, or review fixes fail twice.

At an operational checkpoint, report completed Tasks, observable behavior, fresh evidence, deviations, findings, context synchronized, and next Tasks. Let the user continue, alter maximum batch size, correct work, amend artifacts, or pause.

After all Tasks in a product Epic, invoke verifying-work with epic scope and then reviewing-work with epic-integration mode. Do not enter human acceptance before both pass. Do not start the next Epic before explicit acceptance.

For a confirmed Change without an Epic, proceed from targeted verification to whole-change code review and final verification.
