# Whole-change Code Review

Use after required Epic acceptance or after a Change implementation and its targeted verification.

Check:

- implementation covers the approved Requirement Artifact and design;
- integrated behavior is correct across affected areas;
- business rules, permissions, data integrity, migrations, and recovery are sound;
- public contracts and compatibility match declarations;
- boundaries remain maintainable for future Features;
- existing behavior has not regressed;
- no placeholders, accidental scope, or stale technical context remains.

In Change mode also check:

- implementation stayed within declared impact;
- it did not accidentally introduce Feature-level behavior;
- any newly discovered Feature-level impact is re-routed before completion.

Verdicts: approved, changes-required, upgrade-workflow, blocked.
