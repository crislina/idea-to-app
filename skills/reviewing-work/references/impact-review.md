# Change Impact Review

Use for every provisional Change.

Answer:

1. Does it alter externally observable behavior?
2. Does it change a user flow or business rule?
3. Does it change an API or integration contract?
4. Does it change persistent data?
5. Does it cross important modules?
6. Does it change architectural responsibility?
7. Does it require migration or compatibility handling?
8. Is behavior materially unclear?
9. Could failure cause security, financial, privacy, or data-loss impact?

Return:

    classification: change | feature
    decision: approved | upgrade | clarification-required | blocked
    impact:
      user_flow:
      business_rules:
      api_contract:
      data_model:
      architecture:
      cross_module:
      migration:
      risk:
    required_actions: []

Blocked stops execution and requires human intervention. On upgrade, preserve Change information and expand it into a Feature Spec; do not restart clarification.
