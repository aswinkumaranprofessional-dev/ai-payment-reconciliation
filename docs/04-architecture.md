# 04. Architecture

## System context

```mermaid
flowchart TB
    subgraph Inputs
        L[Ledger export CSV]
        B[Bank settlement CSV]
    end
    subgraph Core["Reconciliation core (deterministic)"]
        I[Ingest and validate]
        M[Matcher<br/>reference pass, fallback pass]
        C[Exception classifier]
    end
    subgraph Assist["Assistant layer (planned, read-only)"]
        E[Evidence bundler]
        LLM[LLM drafts note and proposed cause]
        V[Citation check<br/>claims must map to evidence fields]
    end
    subgraph Review["Human review"]
        UI[Reviewer UI]
        D[Decision]
    end
    A[(Append-only audit log)]

    L --> I
    B --> I
    I --> M --> C
    C -->|matched| OK[Reconciled set]
    C -->|exception| E --> LLM --> V --> UI --> D
    D --> A
    LLM --> A
```

## Design decisions

| Decision | Rationale |
|---|---|
| Deterministic matcher is the source of truth | Matching must be reproducible and auditable. A model adds risk without adding value here |
| AI limited to exceptions | That is where human time goes, and the volume is small enough to review |
| Citation check before display | Prevents unsupported claims from reaching the reviewer |
| Read-only AI component | A wrong suggestion is an inconvenience, not a financial error |
| Reason codes as an enum | Enables consistent reporting and evaluation against ground truth |

## Exception lifecycle

```mermaid
stateDiagram-v2
    [*] --> Open: classified
    Open --> Suggested: AI note drafted
    Open --> Resolved: manual resolution
    Suggested --> Resolved: reviewer accepts or edits
    Suggested --> Open: reviewer rejects
    Resolved --> [*]
```

## Current implementation vs design

The current code implements Ingest, Matcher and Classifier from CSV files. Everything in the Assistant and Review blocks is design only.
