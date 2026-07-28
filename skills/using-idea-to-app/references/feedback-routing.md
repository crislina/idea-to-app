# Feedback and Conflict Routing

When a person corrects work or artifacts disagree:

1. Restate the intended behavior.
2. Identify impact on requirement, design, plan, completed Tasks, pending Tasks, data, compatibility, accepted Epics, and current context.
3. Quote conflicting statements and describe their consequences.
4. Offer options and a recommendation; ask the user to decide.
5. Re-route to the highest affected stage.
6. Preserve already collected information during upgrade or downgrade.
7. Re-run downstream reviews, verification, and acceptance invalidated by the correction.

Do not continue “unaffected-looking” downstream work before impact analysis. Do not silently choose between documentation and code.

Context synchronization:

- accepted user-visible behavior → product context
- verified module, boundary, or integration change → architecture context
- verified schema or persistent relationship → data-model context
- approved long-lived constraint → decision record
