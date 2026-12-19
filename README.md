# AI Governance Risk Assessment — Brightloop Resume-Screening LLM

**Author:** Ummerubab Muhammad Iqbal  
**Framework:** NIST AI RMF 1.0 (Govern · Map · Measure · Manage) + EU AI Act risk classification + ISO/IEC 42001 mapping  
**Scenario:** Brightloop (fictional 50-person B2B SaaS startup) deploys an internal HR/Recruiting AI system to screen and rank job applicant resumes.  
**Classification:** **HIGH-RISK** under EU AI Act Annex III §4 (Employment, workers management and access to self-employment — recruitment and selection, filtering applications, evaluating candidates).

## Why this repo exists

Governance companion to my hands-on AI security work (`ai-prompt-injection-hardening`). Where that project asks *can an attacker break the model?*, this assessment asks *is this AI system lawful, fair, accountable, and safe to operate under NIST AI RMF and the EU AI Act?*

Continues the **Brightloop** fictional company used across my GRC portfolio (Policy Pack, Risk Register, ISO 27001, SOC 2, CIS v8, Vendor Risk, BIA, Access Review).

## Deliverables

- [`01-system-description-and-eu-ai-act-classification.md`](01-system-description-and-eu-ai-act-classification.md)
- [`02-nist-ai-rmf-assessment.md`](02-nist-ai-rmf-assessment.md)
- [`03-gap-register-and-current-state.md`](03-gap-register-and-current-state.md)
- [`04-residual-risk-and-recommendations.md`](04-residual-risk-and-recommendations.md)
- [`05-policy-and-control-references.md`](05-policy-and-control-references.md)

## Summary findings

- **EU AI Act tier:** High-Risk (Annex III §4).
- **Top governance gaps:** no documented bias/fairness testing, no human-oversight SLA, no AI system inventory entry, no candidate transparency notice, undefined retention for training/embedding data.
- **Weakest NIST AI RMF functions:** Measure (bias/robustness testing) and Govern (accountable owner, AI policy, third-party model documentation).
- **Residual risk after mitigations:** Medium — acceptable only with human review before adverse decisions and candidate notice.
