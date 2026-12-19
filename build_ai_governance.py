import os

FILES = {
"README.md": """# AI Governance Risk Assessment — Brightloop Resume-Screening LLM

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
""",

"01-system-description-and-eu-ai-act-classification.md": """# 01 — System Description & EU AI Act Classification

## 1. System identity

| Field | Value |
|---|---|
| System name | Brightloop Resume Screener (`HR-Screen-LLM`) |
| Business owner | Head of People Operations |
| Technical owner | Engineering — Internal Tools team |
| Purpose | Parse resumes, extract structured skills/experience, score candidates, rank shortlist for recruiters |
| Model | Hosted LLM API + local embedding/ranking model (vendor documentation incomplete) |
| Users | Recruiters, hiring managers, HR operations |
| Affected persons | Job applicants (external data subjects) |
| Data processed | Name, contact details, employment history, education, skills, cover letters, inferred seniority; potentially special-category data if voluntarily included |
| Decision impact | Recruiters use ranking to decide who advances to interview |

## 2. Data flow

1. Applicant submits resume via ATS.
2. ATS sends file to `HR-Screen-LLM`.
3. LLM parses resume, extracts structured fields, generates match score and justification.
4. Ranking displayed to recruiter in ATS; recruiter advances, holds, or rejects.
5. Recruiter decision recorded in ATS.
6. Resume + extraction logs retained in cloud storage.

## 3. EU AI Act risk classification

| Tier | Definition | Qualifies? | Reasoning |
|---|---|---|---|
| **Unacceptable** (Art. 5) | Social scoring, manipulative subliminal techniques, exploiting vulnerabilities, untargeted facial scraping, workplace emotion recognition, biometric categorisation | **No** | No prohibited practice identified. |
| **High-Risk** (Art. 6 + Annex III) | Safety components or listed sensitive areas (employment, education, credit, essential services, law enforcement) | **YES — Annex III §4** | Recruitment/selection: AI systems used to analyse and filter job applications, and evaluate candidates. Direct match. |
| **Limited-Risk** (Art. 50) | Chatbots, deepfakes, AI-generated content | No (partly) | Not a user-facing chatbot; candidate transparency still applies. |
| **Minimal-Risk** | Spam filters, games | No | — |

**Conclusion:** `HR-Screen-LLM` is **High-Risk** under EU AI Act Annex III §4. Triggers Art. 9 (risk management), Art. 10 (data governance), Art. 11 (technical documentation), Art. 12 (logging), Art. 13 (transparency), Art. 14 (human oversight), Art. 15 (accuracy/robustness/cybersecurity), Art. 17 (QMS) depending on provider vs deployer role.

**Role note:** If Brightloop uses a third-party hosted model and deploys it internally, Brightloop is likely an **EU AI Act deployer** (Art. 26, Art. 50 obligations: human oversight, input data relevance, monitoring, informing applicants) while the model vendor is the **provider**.
""",

"02-nist-ai-rmf-assessment.md": """# 02 — NIST AI RMF 1.0 Assessment

## GOVERN

**G-1 — No accountable AI system owner or AI governance policy.**  
Internal Tools maintains informally; no named business owner, no approved AI use policy, no inventory entry.  
**Control:** Assign accountable owner (Head of People Ops + Engineering co-owner); create AI System Inventory entry; approve AI Acceptable Use & Governance Policy aligned to Brightloop Policy Pack.

**G-2 — Third-party model/vendor documentation not reviewed.**  
Model card, training-data summary, sub-processors, retention terms uncollected.  
**Control:** Vendor AI Due Diligence questionnaire + model card review before production; link to Vendor Risk Assessment; require breach/incident notification and no-training-on-customer-data terms.

**G-3 — No AI-specific incident response or escalation path.**  
Existing Ransomware IR Playbook does not cover AI harms (biased batch, hallucinated justification, prompt injection via malicious resume text).  
**Control:** AI Incident Response addendum: bias complaint intake, model misbehavior reporting, vendor escalation, candidate appeal route.

## MAP

**M-1 — System purpose and affected persons not formally mapped.**  
No documented intended use vs reasonably foreseeable misuse; candidates not in data map.  
**Control:** Maintain System Description & Data Flow (this repo), intended use, out-of-scope uses, affected persons, data categories, special-category redaction/human-review rule.

**M-2 — High-risk classification and legal obligations not documented.**  
Team unaware of EU AI Act Annex III §4.  
**Control:** Record classification and applicable obligations in system record; review quarterly or on use change.

**M-3 — Context of use not documented (human decision vs automated).**  
Unclear whether rejection can happen without human review.  
**Control:** Document that model ranks and explains only; human recruiter must make adverse decision with audit record.

## MEASURE

**S-1 — No bias or fairness testing.**  
No demographic parity, equal opportunity, or disparate-impact testing; no test set.  
**Control:** Quarterly fairness testing on representative synthetic/redacted set: selection rate by gender/age proxy, false-negative rate across groups, documented thresholds and remediation triggers; score stability under name/address perturbations.

**S-2 — No robustness / prompt-injection testing on untrusted resume content.**  
Resumes are untrusted input; candidate could embed prompt injection or invisible text.  
**Control:** Input sanitization, instruction/data separation, run `ai-prompt-injection-hardening` harness against resume-parsing prompt; log/alert on injection-pattern matches.

**S-3 — No accuracy/quality monitoring or hallucination check.**  
Generated justification may assert skills not present.  
**Control:** Validate extracted fields against resume text; require citations/spans; sample-audit justifications monthly; track extraction precision/recall.

## MANAGE

**A-1 — No risk treatment plan or acceptance criteria.**  
Risks not scored or assigned.  
**Control:** Maintain AI risk register (`04-residual-risk-and-recommendations.md`) with likelihood × impact, owner, treatment, review date.

**A-2 — No human-oversight SLA or override logging.**  
Recruiters can accept/reject without documenting review of AI reasoning.  
**Control:** Add "AI-assisted" flag and human-override reason code in ATS; candidate notice that AI is used; monitor override rates and batch-reject patterns.

**A-3 — No data retention or deletion rule for resumes and model logs.**  
**Control:** Set retention period (e.g., 12 months unless local law requires otherwise), automated deletion job, documented DSAR process.

## Adjacent frameworks

| Framework | Relevance |
|---|---|
| **ISO/IEC 42001** | AI management system: policy, roles, risk assessment, data governance, human oversight, third-party management |
| **NIST AI 600-1** | Generative AI Profile: prompt injection, data privacy, confabulation, information integrity, human-AI configuration |
| **NIST CSF 2.0** | Cross-link to Brightloop NIST CSF risk assessment (Govern/Identify/Protect/Detect/Respond/Recover) |
""",

"03-gap-register-and-current-state.md": """# 03 — Gap Register & Current State

| ID | Domain | Current state | Required / recommended control | Priority | Owner |
|---|---|---|---|---|---|
| AI-G-01 | Governance | No AI policy or inventory | AI Acceptable Use Policy + AI System Inventory entry | High | Head of People Ops / CISO |
| AI-G-02 | Governance | No named accountable owner | Named business + technical owner in inventory | High | Leadership |
| AI-G-03 | Third party | Vendor model card / DPA / retention terms uncollected | Vendor AI due diligence + contract clauses | High | Legal / Procurement |
| AI-G-04 | Incident response | No AI harm/incident addendum | AI IR addendum + candidate complaint path | Medium | Security / HR |
| AI-M-01 | Mapping | No documented system description or affected persons map | Maintain system description & data flow doc | Medium | Engineering |
| AI-M-02 | Legal | EU AI Act High-Risk classification undocumented | Record classification + deployer obligations | High | Legal / Compliance |
| AI-M-03 | Human oversight | Rejection could occur without documented human review | Enforce human-in-the-loop + audit log | High | HR Ops |
| AI-S-01 | Fairness | No bias testing | Quarterly fairness tests + documented thresholds | High | Data / HR |
| AI-S-02 | Security | No prompt-injection/robustness testing on resume input | Input sanitization + run `ai-prompt-injection-hardening` harness | High | Engineering |
| AI-S-03 | Accuracy | No hallucination/justification validation | Span/citation validation + monthly sample audit | Medium | Engineering |
| AI-A-01 | Risk mgmt | No risk register for AI system | AI risk register with scoring + review cadence | Medium | CISO / HR |
| AI-A-02 | Transparency | Candidates not informed AI is used | Candidate notice text at application stage | High | Legal / HR |
| AI-A-03 | Retention | Undefined retention for resumes/logs | Retention schedule + automated deletion + DSAR process | Medium | Legal / IT |
""",

"04-residual-risk-and-recommendations.md": """# 04 — Residual Risk & Recommendations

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
""",

"05-policy-and-control-references.md": """# 05 — Policy & Control References

Reuses Brightloop existing GRC baseline:

| Need | Existing Brightloop artifact | Use here |
|---|---|---|
| Acceptable use / AI rules | Startup Security Policy Pack | Extend with AI Acceptable Use clause (no fully automated adverse decisions, no unapproved models) |
| Risk scoring | Risk Register — Small SaaS Company | Same likelihood × impact and treatment vocabulary |
| Access control / least privilege | Access Review Automation | Resume store access reviewed via existing pipeline |
| Incident handling | Ransomware IR Playbook | Add AI-harm addendum |
| Vendor due diligence | Vendor Risk Assessment | Add AI vendor fields (training data, retention, model card, incident notice) |
| Framework mapping | Security Risk Assessment (NIST CSF) | Cross-reference CSF functions |
| SOC 2 / ISO 27001 | ISO 27001 Gap Assessment, SOC 2 Readiness | Reuse control IDs and evidence expectations |

## Evidence expectations
1. AI System Inventory entry + owner sign-off
2. EU AI Act classification memo (High-Risk, Annex III §4)
3. Candidate transparency notice (versioned text)
4. Human-oversight policy + sample override logs
5. Quarterly fairness test report with metrics/thresholds
6. Prompt-injection test results (canary/ASR report from `ai-prompt-injection-hardening`)
7. Vendor AI due diligence questionnaire + contract clauses
8. Retention/deletion job logs and DSAR handling record
"""
}

for name, content in FILES.items():
    with open(name, "w", encoding="utf-8") as f:
        f.write(content)
    print("Wrote", name)