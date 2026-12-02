# Audit badges

These badges link to a report in this repository. They are made to look different from Skills.sh, Snyk and Vercel indicators, and each says "independent audit" on its face.

## What a badge means

* A named person, Kaung Khant Ko, reviewed one commit of one skill and published a report.
* The report is AI-assisted and subject to human verification. Check the report's status before relying on it.
* It does not mean the skill is safe, unsafe, certified or approved.

## What a badge does not do

* It is not an official Skills.sh, Snyk, Socket or Vercel result.
* Publishing or displaying it does not change anything on Skills.sh.
* It describes only the commit named in the report.

## KSR-2026-001: lean-agent

Self hosted SVG, which does not depend on any third party badge service. Use absolute URLs after the repository is published:

```markdown
[![Independent audit by KiiDev Security Research: KSR-2026-001, Remediation Recommended, Medium, Static](https://raw.githubusercontent.com/kaungkhantko26/agent-security-audits/main/badges/ksr-2026-001-lean-agent.svg)](https://github.com/kaungkhantko26/agent-security-audits/blob/main/audits/2026/KSR-2026-001-lean-agent/REPORT.md)
```

Shields.io alternative, if you prefer it. The wording must stay the same:

```markdown
[![Independent audit KSR-2026-001](https://img.shields.io/badge/independent%20audit%20(KiiDev)-KSR--2026--001%20%C2%B7%20Remediation%20Recommended%20%C2%B7%20Medium%20%C2%B7%20Static-a86a00)](https://github.com/kaungkhantko26/agent-security-audits/blob/main/audits/2026/KSR-2026-001-lean-agent/REPORT.md)
```

## Rules for using a badge

1. The badge must link to the report.
2. Keep the words "independent audit" and the audit ID.
3. If the report is revised or the audited commit changes, the badge text should be updated to match.
4. Do not show a badge for a status the report does not have.

## Note on the links

The links above point to files that exist only after the branch is merged and pushed to the default branch. Until then they will return 404.
