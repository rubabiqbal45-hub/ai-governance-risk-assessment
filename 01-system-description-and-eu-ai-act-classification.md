# 01 — System Description & EU AI Act Classification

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
