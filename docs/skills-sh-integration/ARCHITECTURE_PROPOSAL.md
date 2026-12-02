# Proposed integration architecture

**Status: proposal only.** Nothing described here exists. Skills.sh has not agreed to any of it, and it has not been tested against any Skills.sh system. It is a starting point for discussion with the maintainers.

## Design constraints taken from the existing CLI

From `vercel-labs/skills` v1.10.0 (see [RESEARCH.md](RESEARCH.md)):

* Audit data is fetched from the Skills.sh service by source and skill name.
* Providers are a constant in the CLI. New ones need code in the CLI and data from the service.
* The lookup is advisory and fails open.
* Only public repositories are looked up.

So an integration would be mostly a server side change, plus a small CLI change if independent reviews should appear in the terminal.

## Components

```
 Auditor repo (public)            Skills.sh side (proposed)                 Consumers
 ---------------------            -------------------------                 ---------
 registry.json  ────fetch───▶  1. Auditor registry (reviewed, verified)
 audits/*/audit.json ─fetch──▶ 2. Ingestion + validation
 audits/*/audit.sarif              schema check, SHA check, identity check
                               3. Store: independent_reviews (per skill, per SHA)
                               4. Freshness job (compare SHA with skill head)
                                                                     ┌──▶ skill page section
                               5. Read API / existing audit endpoint ─┼──▶ CLI table row (optional)
                                                                     └──▶ JSON output (`add --json`)
 Owner response, dispute  ────▶ 6. Moderation and correction queue
```

## 1. Auditor registration

* Request by pull request or form with: GitHub account, organisation name, profile URL, report repository, disclosure policy URL, conflict-of-interest statement, AI-use statement.
* Maintainers review and may approve, limit or decline. Declined requests can reapply.
* Identity check: the registrant proves control of the GitHub account and of the report repository, for example by committing a file with a maintainer supplied token.

## 2. Report ingestion

* Pull, never push. Skills.sh periodically fetches the registered repository's `registry.json` and each referenced `audit.json`.
* A report is accepted only if it passes validation.

## 3. Validation

* JSON Schema (draft 2020-12) for `audit.json`, versioned by `schemaVersion`.
* SARIF 2.1.0 structural validation when `audit.sarif` is present, and a consistency check against `audit.json` as in `scripts/validate.py`.
* Commit check: `target.commitSha` must exist in `target.repository`, and the skill listing URL must match the skill.
* Content rules: AI-use is disclosed, no claims of official status, a disclosure status is present, and evidence permalinks point at the audited SHA.

## 4. Status mapping

Skills.sh decides this, not the auditor. Options:

| Independent assessment | Option A: separate label | Option B: map to existing statuses |
| --- | --- | --- |
| No findings above informational | Independent review: no issues found | Pass |
| Remediation recommended | Independent review: remediation recommended | Warn |
| Confirmed vulnerability | Independent review: vulnerability reported | Fail |

Option A avoids mixing human and automated verdicts. In both options, independent reviews would not hide a skill from search on their own, and would not feed any automatic removal.

## 5. Freshness

* On each skill update, compare the skill's head SHA with each report's SHA.
* States: current (same SHA), behind by N commits, and unknown (history not available).
* Stale reports stay visible but are labelled.

## 6. Attribution and responses

* Show auditor name, organisation, profile link, report link, method and date.
* Owner response: a short text from the repository owner, verified by GitHub login.
* Dispute: opens a thread linked from the report. Maintainers can label a report disputed, ask for a revision, or remove it.

## 7. Abuse resistance

| Risk | Control |
| --- | --- |
| Fake auditor | Registration review, GitHub identity proof |
| Fake report for a skill the auditor never read | Cannot be fully prevented. Mitigated by public evidence, owner response, disputes, reputation over time |
| Report for a SHA that does not exist | SHA check |
| Impersonating a platform or another auditor | Content rules, name collision checks, revocation |
| Harassing a skill author | Rate limits, moderation, owner response, disputes |
| Report changed after approval | Pin by commit of the auditor repo, re-validate on change, show revision history |
| Spam | Registration review, per-auditor limits |

Signing reports (for example with sigstore or GitHub artifact attestations) would raise the bar further and could come later.

## 8. CLI changes (optional)

If wanted in the terminal, add a fourth column or an "Independent" line in `buildSecurityLines`, extend `PartnerAudit` with optional auditor fields, and keep the fail-open behaviour. The `--json` output would add an `independent` array.

## 9. Pilot idea

Start with one or two registered auditors, a handful of skills, a separate label (Option A), no effect on ranking or hiding, and a review after a few weeks.

## Open questions

Who owns the audit service and registry? Is a separate label acceptable? What identity bar do the maintainers want? Is a data feed acceptable, or would they prefer to run their own reviews only? These are for the maintainers to answer.
