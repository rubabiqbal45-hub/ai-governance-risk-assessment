# 04 — Residual Risk & Recommendations

**Scoring:** Likelihood × Impact (1–5 each) → 1–25. Bands: 1–6 Low · 7–12 Medium · 13–19 High · 20–25 Critical.

| ID | Risk | L | I | Score | Treatment | Residual | Rationale |
|---|---|---|---|---|---|---|---|
| R-01 | Discriminatory ranking against protected groups | 3 | 5 | 15 | **Mitigate** | Medium (8) | Bias testing + human review + notice reduce but do not eliminate; legal/reputational impact remains if test set unrepresentative. |
| R-02 | Prompt injection via resume text overrides scoring | 4 | 4 | 16 | **Mitigate** | Low (4) | Input separation + sanitization + red-team harness; model still untrusted so monitoring required. |
| R-03 | Hallucinated justification misleads recruiter | 3 | 3 | 9 | **Mitigate** | Low (3) | Span validation + monthly sample audit. |
| R-04 | Vendor trains on Brightloop candidate data | 2 | 5 | 10 | **Mitigate / Escalate** | Medium (6) | Contract clause preferred; if vendor refuses, escalate to CISO/legal and consider local model. |
| R-05 | EU AI Act non-compliance (deployer transparency/oversight) | 3 | 4 | 12 | **Mitigate** | Low (4) | Notice + human oversight + records + classification record. |
| R-06 | Unauthorized access to resume store | 2 | 4 | 8 | **Mitigate** | Low (3) | Reuse Brightloop Access Review Automation + least privilege + encryption. |
| R-07 | Over-reliance: recruiter rubber-stamps AI ranking | 4 | 3 | 12 | **Mitigate** | Medium (6) | Override logging + audit of override rates; training on critical review. |
| R-08 | Special-category data in resumes processed silently | 2 | 5 | 10 | **Mitigate** | Low (4) | Redact/flag special-category fields before scoring; document lawful basis. |

## Treatment summary
- **Mitigate:** R-01, R-02, R-03, R-05, R-06, R-07, R-08.
- **Escalate:** R-04 if vendor refuses no-training clause; any residual High score after mitigation to Leadership/CISO.

## Phased roadmap
**Phase 1 (0–30 days):** Assign owner + inventory entry; record EU AI Act classification; add candidate notice + human review before rejection; add prompt-injection sanitization + run hardening harness; apply retention and access restriction.
**Phase 2 (30–90 days):** Bias/fairness test set + quarterly procedure; justification span validation; Vendor AI due diligence + contract clauses; AI IR addendum + candidate appeal route; override logging.
**Phase 3 (90–180 days):** Formalize AI Management System docs aligned to ISO/IEC 42001; re-assess after first bias test and prompt-injection re-test; tabletop AI harm scenario.

## Cross-link
Prompt-injection/robustness findings are tested in practice in `ai-prompt-injection-hardening` (15-attack suite, canary instrumentation, baseline 26.7% → hardened 0.0% ASR).
