# 05 — Policy & Control References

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
