---
name: using-idea-to-app
description: Use for any request to create, extend, change, fix, refactor, resume, review, or complete application work; inspect repository and workflow state, route it as Idea, Feature, or Change, recover unfinished work, and orchestrate the minimum safe capability chain.
---

# Using Idea to App

Act as Router and orchestrator. Do not implement specialist capabilities described by other Skills.

1. Inspect repository and workflow state.
2. Detect whether the user intends to resume matching unfinished work.
3. Classify the request as idea, feature, or provisional change.
4. Emit the structured route contract from [references/routing-rules.md](references/routing-rules.md).
5. Invoke the next capability Skill.
6. Re-route after every material gate or human correction.
7. Stop immediately on blocked and require human intervention.
8. Synchronize current product context when a change becomes a verified or human-accepted fact.
9. Mark work complete only after required reviews, final verification, and context synchronization pass.

For “continue”, follow [references/resume-rules.md](references/resume-rules.md). Continue is recovery, not a workflow.

Use [references/workflow-state-schema.md](references/workflow-state-schema.md) for stage and classification names. Use [references/feedback-routing.md](references/feedback-routing.md) when a person corrects work or documents conflict.

Never create Idea-, Feature-, Change-, Bug-, Hotfix-, or Continue-specific implementation Skills.
