# 01. Problem and opportunity

## Problem statement

Finance and operations teams at payment companies and merchants must confirm that every transaction their system recorded was settled correctly by banks and networks. Clean matches are automated. The remainder, the **exceptions**, are triaged and resolved by people, usually across spreadsheets, bank portals and ticket threads.

Pain points this prototype targets:

1. **Slow investigation.** Working out why an item did not match means pulling evidence from several sources.
2. **Inconsistent resolution.** Outcomes depend on who handles the case and what they remember.
3. **Weak audit trail.** The reasoning behind a resolution is often not recorded.
4. **Delayed visibility.** Open exceptions age, and unresolved differences can hold up settlement and reporting.

## Why now

LLMs are good at reading mixed evidence (references, amounts, timestamps, notes) and writing a clear summary. That maps to the investigation step, not the matching step. Matching is better done with deterministic rules.

## Market opportunity (qualitative)

Reconciliation is a standing need for every business that accepts digital payments: payment aggregators and gateways, marketplaces, lenders collecting repayments, and enterprises with many payment channels. Existing solutions range from in-house scripts to dedicated reconciliation platforms. The opportunity this project explores is narrower than "replace reconciliation software": **make exception investigation faster, more consistent and auditable.**

Market size figures are deliberately not stated here. They would need a sourced analysis, which is on the roadmap.

## Hypotheses to validate

| # | Hypothesis | How to test |
|---|---|---|
| H1 | Most exception time is spent gathering evidence, not deciding | Time-and-motion study with operations users |
| H2 | AI-drafted notes cut investigation time without lowering accuracy | A/B comparison on synthetic cases with known causes |
| H3 | Reviewers trust AI suggestions only when evidence is shown alongside | Reviewer interviews on prototype |

## Out of scope

- Moving money, or any write access to payment systems
- Replacing the deterministic matcher
- Regulatory reporting
