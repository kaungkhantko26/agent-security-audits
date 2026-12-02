# Public feature request draft (not submitted)

For https://github.com/vercel-labs/skills/issues. This is the public version. It contains no findings about any specific skill. Items in square brackets must be completed or removed before posting.

---

**Title:** [Feature Request] Support Independent Security Auditors and External Skill Audit Reports

## Summary

I would like to ask whether Skills.sh would be open to showing security reviews from independent, named human auditors next to the existing automated providers, and what the maintainers would need in order to consider it. I am not asking for approval, and I do not claim any official status. I am asking for guidance.

I am Kaung Khant Ko, an independent researcher working under the name KiiDev Security Research (https://github.com/kaungkhantko26). My reports are AI-assisted and are verified by me before publication.

## Background

From reading the open source CLI (`src/security/audit.ts`, v1.10.0), audit data comes from the Skills.sh service, and the providers Gen, Socket and Snyk are defined in the CLI. I could not find documentation on how a provider is added or whether independent auditors can take part. [Reference and summarise issue 1552 and the ATR audit integration proposal here, after reading them. Say how this request differs or builds on it. If they are the same idea, offer to move the discussion there.]

## Why this could help skill users

* **Human-led review.** A person reads the whole skill and can explain intent.
* **Context for scanner findings.** Automated results are useful but short on why. A reviewer can say whether a flag matters in context.
* **Transparent method.** Each report states how it was made and what it did not cover.
* **Commit-specific.** An assessment is tied to one SHA, so users can tell if it still applies.
* **Reproducible evidence.** Findings point to exact lines with permalinks.
* **Responsible disclosure.** Owners are told first and can respond publicly.
* **Remediation verification.** A reviewer can re-check a fix and say so.
* **Machine-readable output.** JSON, and SARIF 2.1.0 where it fits.
* **More transparency overall**, including when reviewers and scanners disagree.

## Proposal

This is a sketch to start a conversation. Every part is open to change, and I do not know the platform's internals.

### 1. Auditor identity

Auditors register with a verified GitHub account and a public profile that lists affiliations, conflicts of interest and AI use. A maintainer-run review decides who is listed. No payment or ranking is involved.

### 2. Report ingestion

Auditors publish reports in their own public repository. Skills.sh would read a small index file or API from a registered location, so reports stay under the auditor's control and in version history. A pull request or a registration form could be the entry point.

### 3. Format and validation

A versioned JSON format, validated against a published JSON Schema, with optional SARIF 2.1.0. A draft is at https://github.com/kaungkhantko26/agent-security-audits (`schemas/audit.schema.json`, format version 0.1.0). It is a community draft and not an official format, and I am happy to adapt it to whatever Skills.sh prefers, or to drop it.

### 4. Commit-specific verification

Each report names a full commit SHA. The platform checks that the SHA exists in the skill's repository and compares it with the skill's current head.

### 5. Freshness

Show "audited at abc1234" and mark a report as stale when the skill has moved on, for example "audited commit is 14 commits behind".

### 6. Independent status labels

Independent reviews get their own label and styling so they are never confused with automated providers or with a platform verdict. They would map to pass, warn or fail only if the maintainers define that mapping, and could otherwise show a separate "independent review" state.

### 7. Reviewer attribution

Show the auditor's name and link to their profile and report.

### 8. Maintainer and owner responses

Skill owners can attach a short response to a report. Maintainers can hide or label a report that breaks the rules.

### 9. Correction and dispute

A visible way to dispute a finding, with the report revised or withdrawn when the evidence supports it. Revision history stays public.

### 10. Protection against fraudulent submissions

* Reports are fetched from a registered repository, not uploaded.
* The auditor's GitHub identity must match the registered one.
* The audited SHA must exist in the target repository.
* Reports that claim to be official, or that impersonate another party, are rejected.
* Rate limits, a revocation process and a review queue for new auditors.
* Optional signing of reports, for example with sigstore or GitHub attestations, later on.

## Example

I have prepared a first audit of one public skill as a worked example of the format. I am holding it back while I follow responsible disclosure with the skill's owner, and I do not want to discuss specific findings in public yet. [Option: attach a synthetic example record with made-up values to show the format.] I can share the real example with the maintainers privately if that would help.

## Questions for the maintainers

1. Is independent auditor support something you would consider at all?
2. Is there a documented or planned way to register as a provider, and who should I talk to?
3. What technical requirements would a source need to meet: format, API, uptime, coverage?
4. What eligibility and identity checks would you want?
5. Would you want independent audits to map onto pass, warn and fail, or appear separately?
6. How should disputes between a reviewer and a scanner be handled?
7. Would a small pilot with a few skills make sense, or is a different approach better?

## Scope and expectations

This request does not assume any particular answer. If the maintainers prefer another approach, or no change, I would still appreciate pointers to anything that already exists.

---

*Draft prepared with AI assistance and reviewed by the author before posting.*
