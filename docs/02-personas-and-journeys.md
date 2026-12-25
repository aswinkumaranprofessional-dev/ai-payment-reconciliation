# 02. Personas and user journeys

Personas are working archetypes based on common roles in payments operations. They are not drawn from specific individuals or from research conducted for this project.

## Personas

### Reconciliation analyst (primary)
- **Goal:** clear the exception queue each day with correct resolutions.
- **Frustrations:** hopping between systems to collect evidence, repeating the same checks, unclear priorities.
- **Needs:** one view of all evidence for an exception, a suggested likely cause, an easy way to confirm or override.

### Finance operations manager
- **Goal:** predictable close, low aged-exception backlog, clean audits.
- **Frustrations:** poor visibility into why items are open, inconsistent resolutions across analysts.
- **Needs:** ageing and root-cause reporting, evidence of control.

### Risk and compliance reviewer
- **Goal:** confidence that automated assistance cannot silently change financial records.
- **Needs:** full audit log, clear separation between suggestion and decision.

## Journey: resolving an amount mismatch

```mermaid
journey
    title Analyst resolves an amount mismatch
    section Today (manual)
      Open exception in queue: 3: Analyst
      Pull ledger and bank records separately: 2: Analyst
      Compare, suspect a fee deduction: 3: Analyst
      Check fee schedule in another document: 2: Analyst
      Write resolution note: 3: Analyst
    section With the assistant
      Open exception with evidence pre-collected: 5: Analyst
      Read suggested cause and cited evidence: 4: Analyst
      Confirm or override: 5: Analyst
      Resolution note drafted and logged: 5: Analyst
```

The scores are illustrative of the intended experience and are not measured data.

## Journey: manager reviews ageing

1. Open the exceptions dashboard and filter by age and reason.
2. Drill into a cluster (for example, many duplicate settlements from one source).
3. Assign, escalate, or flag a recurring cause for a process fix.
