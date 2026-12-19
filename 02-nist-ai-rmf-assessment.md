# 02 — NIST AI RMF 1.0 Assessment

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
