---
name: verifying-work
description: Use after Task implementation, after all Tasks in an Epic, and before final completion; gather fresh risk-appropriate evidence for task, epic, or final scope and forbid success claims when the current revision lacks complete passing evidence.
---

# Verifying Work

Read [references/verification-strategies.md](references/verification-strategies.md). Require scope, Requirement Artifact, verification contract, and current code revision.

## Task scope

Run the Task-specific commands and interactions. Prove its completion criteria and direct regression constraints. Record evidence before Task review or the next Task.

## Epic scope

After all Epic Tasks pass, exercise the integrated product capability using real UI, API, persistence, permissions, and integrations where practical. Prepare evidence for Epic Integration Review and Human Product Acceptance.

## Final scope

After whole-change code review fixes, run complete project checks and every required final acceptance flow. Confirm previously accepted UI and APIs still work. Evidence must correspond to the latest revision.

Return passed, failed, or blocked with commands, exit codes, interactive outcomes, warnings, verified claims, revision, and timestamp.

Previous runs, implementer reports, expected outcomes, and review opinions are not fresh evidence. On failure, state actual status and return to the earliest affected stage.
