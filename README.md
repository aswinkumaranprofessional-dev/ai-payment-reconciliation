# ai-payment-reconciliation

A prototype exploring how AI can assist payment reconciliation: deterministic matching first, then AI-assisted investigation of the exceptions that rules cannot resolve.

> **Status: prototype, synthetic data only.** Not production-ready and not connected to any real payment system. It is not CAMSPay work.

## Problem

Payment teams reconcile what their platform recorded against what banks and networks settled. Most transactions match cleanly. The rest (amount differences, timing gaps, missing references, duplicates) become exceptions that people investigate one by one. See [docs/01-problem-and-opportunity.md](docs/01-problem-and-opportunity.md).

## Approach

```mermaid
flowchart LR
    A[Platform ledger] --> M
    B[Bank / settlement file] --> M
    M[Deterministic matcher] -->|matched| OK[Reconciled]
    M -->|unmatched or mismatched| X[Exception queue]
    X --> AI[AI investigation assistant<br/>summarise evidence, propose cause]
    AI --> H[Human reviewer confirms or overrides]
    H --> R[Resolution + audit log]
```

The matcher is plain code and is the source of truth for what matched. The AI layer (planned) only drafts investigation notes for exceptions. It cannot mark anything reconciled.

## What exists today

| Component | State |
|---|---|
| Product documentation (problem, personas, PRD, architecture, metrics, roadmap) | Written |
| Deterministic matcher (`src/matcher.py`) | Working on synthetic data |
| Synthetic data generator with injected faults (`src/generate_data.py`) | Working |
| Unit tests (`tests/`) | Working |
| AI investigation assistant | Not built. Specified in the PRD |

## Quick start

```bash
python src/generate_data.py          # writes data/ledger.csv and data/bank.csv
python src/matcher.py                # prints a summary and writes data/exceptions.csv
python -m unittest discover tests
```

Requires Python 3.9+ and the standard library only.

## Project structure

```
ai-payment-reconciliation/
├── README.md
├── docs/
│   ├── 01-problem-and-opportunity.md
│   ├── 02-personas-and-journeys.md
│   ├── 03-prd.md
│   ├── 04-architecture.md
│   └── 05-metrics-risks-roadmap.md
├── src/
│   ├── generate_data.py
│   └── matcher.py
├── tests/
│   └── test_matcher.py
└── data/                    # generated, git-ignored
```

## Limitations

- Synthetic data only. Real settlement files are messier than anything generated here.
- Matching rules are simplified and cover one-to-one matches by reference, with an amount-and-date fallback.
- No real results are claimed. Any numbers printed by the scripts describe the synthetic data only.

## Author

Aswin Kumaran Rajalingam, Product Manager. [LinkedIn](https://www.linkedin.com/in/aswin-kumaran-rajalingam/)
