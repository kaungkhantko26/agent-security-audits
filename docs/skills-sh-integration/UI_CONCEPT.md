# Concept: independent audit on a skill page

**This is a proposed interface, not an existing or approved integration.** It is not a screenshot of Skills.sh and Skills.sh has not agreed to show anything like it. It is here to make the proposal easier to discuss.

## Proposed layout (lean-agent as an example)

```
SECURITY AUDITS

  Snyk                                     FAIL
  (automated)                              view details

  Socket                                   [as shown today]
  Gen Agent Trust Hub                      [as shown today]

  INDEPENDENT REVIEW (proposed)
  --------------------------------------------------------------
  KiiDev Security Research                 WARN / REMEDIATION RECOMMENDED
  Auditor:         Kaung Khant Ko
  Method:          Independent AI-assisted static analysis
  Audit ID:        KSR-2026-001
  Audited commit:  d00dfdd   (current)
  Human verified:  pending
  Owner response:  none yet

  [ View security report ]    [ Dispute or respond ]
```

## Notes on the design

* **Separate section.** The independent review sits under its own heading so no one reads it as an automated provider or a platform verdict.
* **Named person.** The auditor's name is shown, not only the organisation.
* **Method and AI use** are visible without opening the report.
* **Commit and freshness.** "Audited commit d00dfdd (current)" becomes "14 commits behind" when the skill moves on.
* **Human verification** is shown as a state. A report that is still pending shows pending.
* **Owner response and dispute** are visible from the start.

## Label wording

WARN is used here only because the final audit is rated Medium, with no confirmed vulnerability, and the recommended action is to fix design issues. It matches the draft status `remediation-recommended`. If Skills.sh has its own rules for warn, those would take priority, and a separate label could be used instead.

| Audit result | Suggested independent label |
| --- | --- |
| No findings above informational | NO ISSUES FOUND |
| Medium or low findings, no confirmed vulnerability | REMEDIATION RECOMMENDED (WARN if mapped) |
| Confirmed vulnerability | VULNERABILITY REPORTED (FAIL if mapped) |
| Disputed | DISPUTED |
| Stale | audited commit differs from current |

## Terminal sketch

```
Security Risk Assessments
                 Gen        Socket      Snyk
lean-agent       [today]    [today]     [today]

Independent review (proposed): KiiDev Security Research, KSR-2026-001
  Remediation recommended, audited commit d00dfdd, human verification pending
  Review: https://github.com/kaungkhantko26/agent-security-audits/blob/main/audits/2026/KSR-2026-001-lean-agent/REPORT.md
```

## What this does not claim

It does not show real Skills.sh data, a real verdict for lean-agent from Skills.sh, or any agreement with Skills.sh, Vercel or Snyk.
