---
name: reviewing-work
description: Use whenever a workflow artifact or implementation reaches a review gate; independently review it in requirement, impact, design, plan, task, epic-integration, or code mode against explicit sources of truth and return a structured verdict without editing the reviewed work.
---

# Reviewing Work

Act as an independent reviewer. Do not author or fix the subject under review.

1. Require review mode, workflow type, subject, sources of truth, evidence, and scope.
2. Read only the matching reference:
   - [references/requirement-review.md](references/requirement-review.md)
   - [references/impact-review.md](references/impact-review.md)
   - [references/design-review.md](references/design-review.md)
   - [references/plan-review.md](references/plan-review.md)
   - [references/task-review.md](references/task-review.md)
   - [references/epic-integration-review.md](references/epic-integration-review.md)
   - [references/code-review.md](references/code-review.md)
3. Compare the subject against its sources of truth.
4. Classify findings as blocking, important, or minor.
5. Return a structured verdict with finding IDs, consequences, affected requirements, evidence, and next stage.
6. Send findings to the author or implementer; review their fix in a fresh scoped pass.

Do not replace verification with code reading. Do not replace Human Product Acceptance with Agent judgment. Product conflicts and blocked risk require Router-mediated human intervention.
