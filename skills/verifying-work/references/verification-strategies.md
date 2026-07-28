# Verification Strategies

Match evidence to risk:

- UI and copy → browser or interactive inspection
- business rules and transformations → targeted automated tests
- permissions and security → positive and negative automated tests
- database changes → migration, rollback when required, and read/write evidence
- public APIs → contract, authentication, compatibility, and error examples
- external integrations → sandbox or real-response evidence where safe
- bugs → regression evidence
- internal refactors → unchanged public behavior and regression suite
- documentation and configuration → referenced command or behavior works

## Output contract

    verification_scope: task | epic | final
    decision: passed | failed | blocked
    code_revision: <revision>
    verified_at: <timestamp>
    commands:
      - command:
        exit_code:
        result:
    interactive_flows:
      - name:
        result:
    verified_claims: []
    warnings: []
    failures: []

High-risk logic requires automated evidence. Final completion requires fresh overall evidence. A blocked result stops execution and requires human intervention.
