# 03. Product requirements document

| | |
|---|---|
| **Product** | AI-assisted payment reconciliation (prototype) |
| **Author** | Aswin Kumaran Rajalingam |
| **Status** | Draft v0.1 |
| **Scope** | Prototype on synthetic data. Not a production specification |

## 1. Objective

Reduce the time and inconsistency of resolving reconciliation exceptions by pairing a deterministic matcher with an AI assistant that gathers evidence and proposes a likely cause for human confirmation.

## 2. Non-goals

- Autonomous resolution or write access to any financial system
- Real customer or bank data
- Replacing the matching rules with a model

## 3. Users

Reconciliation analyst (primary), finance operations manager, compliance reviewer. See [02](02-personas-and-journeys.md).

## 4. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-1 | Ingest a ledger file and a bank settlement file in CSV | Must |
| FR-2 | Match by reference and compare amounts within a configurable tolerance | Must |
| FR-3 | Fallback matching for records missing a reference, using amount and date, and refusing to match when more than one candidate exists | Must |
| FR-4 | Classify each unmatched item with a reason code: `amount_mismatch`, `missing_in_bank`, `missing_in_ledger`, `duplicate_in_bank`, `ambiguous_fallback_match` | Must |
| FR-5 | Export the exception list | Must |
| FR-6 | For each exception, assemble an evidence bundle (both records, related records by reference, amount difference) | Should |
| FR-7 | Generate a draft investigation note and a proposed cause, citing only fields from the evidence bundle | Should |
| FR-8 | Let the reviewer accept, edit or reject the proposal, and record the decision | Should |
| FR-9 | Append-only audit log of every suggestion and decision | Should |
| FR-10 | Ageing and root-cause summary of exceptions | Could |

## 5. Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-1 | **Determinism.** The matcher produces identical output for identical input |
| NFR-2 | **Separation of duties.** The AI component has read-only access to the evidence bundle and cannot change match status |
| NFR-3 | **Traceability.** Every proposed cause links to the specific fields it used |
| NFR-4 | **Privacy.** Production use would require masking or tokenising personal and card data before any model call. The prototype uses synthetic data only |
| NFR-5 | **Reliability.** If the AI service is unavailable, exceptions remain fully workable manually |
| NFR-6 | **Performance.** Target to be set after volume assumptions are validated with a real user |

## 6. Draft API design (planned)

```
POST /reconciliations              Upload ledger and bank files, start a run
GET  /reconciliations/{id}         Run status and summary counts
GET  /reconciliations/{id}/exceptions?reason=&status=
GET  /exceptions/{id}              Exception with evidence bundle
POST /exceptions/{id}/suggestion   Request an AI-drafted note (read-only)
POST /exceptions/{id}/decision     Reviewer accepts, edits or rejects (writes audit log)
GET  /exceptions/{id}/audit        Full history for the exception
```

## 7. Acceptance criteria (prototype)

- Matcher output on the synthetic dataset agrees with the injected-fault ground truth for every exception type, and any disagreement is explained.
- For each AI-drafted note, every factual claim can be traced to a field in the evidence bundle.
- No code path lets the AI component change a record's status.

## 8. Open questions

- Which exception types dominate in real operations? (Needs user input)
- What tolerance and timing rules differ by payment method?
- What evidence do analysts actually need that is not in the two files?
