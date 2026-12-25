# 05. Success metrics, risks and roadmap

## Success metrics

No baseline or result is claimed yet. These are the measures the prototype is designed to produce.

| Metric | Definition | How measured |
|---|---|---|
| Match rate | Matched items / total ledger items | Matcher output |
| Classification accuracy | Exceptions whose reason code equals injected ground truth | Synthetic data with `truth` column |
| Time per exception | Median minutes to resolution, with and without AI notes | Timed sessions on synthetic cases |
| Resolution accuracy | Share of resolutions with the correct cause | Compared with ground truth |
| Suggestion acceptance | Share of AI proposals accepted unchanged | Decision log |
| Unsupported-claim rate | AI note claims not traceable to evidence | Citation check and manual sampling |

**Guardrail metric:** zero cases where AI output changed a record's status.

## Risks and limitations

| Risk | Impact | Mitigation |
|---|---|---|
| Synthetic data is cleaner than reality | Results overstate real performance | State this plainly. Validate on anonymised real-world patterns before drawing conclusions |
| LLM states a plausible but wrong cause | Reviewer wastes time or accepts an error | Evidence citations, citation check, human decision, track unsupported-claim rate |
| Over-reliance on suggestions | Reviewers stop checking | Show evidence first, track acceptance rate for rubber-stamping |
| Sensitive data sent to a model | Privacy and regulatory breach | Mask data before model calls, restrict to approved providers, never use real data in this prototype |
| Rules miss real-world edge cases (partial settlements, batching, refunds, FX) | Matches or exceptions are wrong | Extend rules incrementally with test cases |
| Misread as production-ready | Reputational damage | Prominent prototype labelling in every README |

## Roadmap

| Phase | Focus | Exit criterion |
|---|---|---|
| **0. Foundation** (done) | Matcher, data generator, tests, PRD | Tests pass, docs complete |
| **1. Realism** | Partial settlements, refunds, batched settlements, per-method timing rules | Matcher handles each with tests |
| **2. Evidence bundler** | Assemble evidence per exception | Bundle contains all fields the PRD lists |
| **3. AI assistant** | Draft notes with citation check | Measured unsupported-claim rate on synthetic cases |
| **4. Reviewer UI and audit log** | Accept, edit, reject flow | Walkthrough with at least one real operations user |
| **5. Evaluation write-up** | Publish method and results in [ai-fintech-lab](https://github.com/aswinkumaranprofessional-dev/ai-fintech-lab) | Includes negative findings |
