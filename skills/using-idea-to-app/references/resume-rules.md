# Resume Rules

Continue only when the request explicitly names unfinished work, semantically matches the active change, continues the current session, or the user confirms the detected work. If another unfinished change exists while the user requests unrelated work, ask which one to pursue.

## Evidence priority

1. Explicit active Task or workflow state
2. Approved implementation plan
3. Latest review reports
4. Latest verification evidence
5. Working tree and recent commits
6. Requirement and design artifacts
7. Code inference

Confirm evidence belongs to the active change.

## Resume point

- Missing or unclear requirement → clarify
- Requirement not approved → requirement-review
- Required design missing → design
- Design not approved → design-review
- Required plan missing → planning
- Plan not approved → plan-review
- Approved plan, no active Task → next incomplete Task
- Partial active Task → inspect diff, resume implementation, verify, review
- Implementation complete, review missing → code-review
- Review changes requested → implement fixes, return to review
- Review approved, verification missing → verifying
- Epic implemented, acceptance missing → epic verification and acceptance
- Verification passed, context sync missing → context sync
- All completion gates satisfied → report already complete

When artifacts say “not started” but implementation exists without review or evidence, resume at code review, not verification and not implementation.

Do not create a new recovery document unless existing state is insufficient; update existing workflow state with recovered facts.
