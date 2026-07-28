# Workflow State Schema

Use these exact values.

    workflow_type: idea | feature | change
    resume_mode: true | false
    classification_status: provisional | confirmed | upgraded | downgraded
    previous_workflow_type: null | idea | feature | change

Allowed stages:

- inspect
- clarify
- requirement-review
- design
- design-review
- planning
- plan-review
- implementing
- task-review
- epic-verification
- epic-integration-review
- human-acceptance
- code-review
- verifying
- updating-context
- completed
- blocked

Allowed status values: not-started, in-progress, changes-requested, blocked, completed.

Also record active requirement, design, plan, Epic, Task, latest reliable gate, completed Tasks, outstanding findings, latest evidence revision, context-sync status, and next action.

Blocked state must include reason, risk, safe alternatives when available, and human_intervention_required: true.
