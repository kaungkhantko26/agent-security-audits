# Research: how Skills.sh handles security audits

Researched on 2026-12-02. This note separates what was seen in primary sources from what was not.

## Sources and what could be read

| Source | Result |
| --- | --- |
| https://github.com/vercel-labs/skills (cloned read only, commit `e097e34892e30a76539f93a228a84a321321c2f7`, package version 1.10.0) | Read in full. Primary evidence below. |
| https://skills.sh, /audits, the lean-agent page | **Not reachable.** The audit environment blocks the host. Nothing here is taken from reading those pages directly. |
| https://github.com/vercel-labs/skills/issues/1552 | **Not read.** The issue is not available through the git clone, and GitHub API access to that repository was not granted. Anything about its content is unknown. |
| https://vercel.com/changelog/automated-security-audits-now-available-for-skills-sh | Not fetched. Its title and a short summary appeared in web search results, and those are used below as secondary evidence only. |
| Web search result snippets for skills.sh provider pages | Secondary evidence. |

## Answers to the nine questions

**1. How does Skills.sh obtain and display audit results?**
The CLI, in `src/security/audit.ts`, requests `https://www.skills.sh/tele/audit?source=<owner/repo>&skills=<names>` and, for flagged skills, `https://skills.sh/api/v1/skills/audit/<source>/<skill>`. The response is keyed by provider. The CLI shows a table with Gen, Socket and Snyk columns, and for flagged skills it shows provider, status, severity, summary and categories, with a link to `https://skills.sh/<owner>/<repo>/<skill>/security/<provider-slug>`. It asks for confirmation with a default of No when a skill is flagged, unless `-y` is given. `--bypass-audit` skips the check, and disabling telemetry also disables audit requests. How the server produces the data is not in this repository.

Web search results also say the site shows audit results on each skill page and that Vercel's announcement names Gen, Socket and Snyk as partners. Those are secondary.

**2. Can independent researchers submit individual audit reports?**
Not documented anywhere I could read. No submission endpoint or process appears in the CLI source or its docs.

**3. Is there a documented provider registration process?**
Not found in the repository or its docs. The README links to skills.sh and the Agent Skills specification and says nothing about becoming an audit provider.

**4. Does the platform support external JSON, SARIF, API endpoints or signed reports?**
Not documented. The CLI only reads, and it has no ingestion code. The response shape it expects has fields `risk`, `alerts`, `score`, `analyzedAt`, `provider`, `status`, `summary`, `riskLevel` and `categories`. That is the CLI's consumption format, not a submission format. There is no mention of SARIF or signatures.

**5. Can an independent human auditor be credited on a skill page?**
Not documented. The CLI has no auditor name field. Skills.sh page layout could not be read.

**6. Does the integration need changes to the Skills CLI or private Skills.sh infrastructure?**
Both, as far as can be inferred. The providers are a hardcoded constant in the CLI:

```ts
export const AUDIT_PROVIDERS = [
  { key: 'ath',    shortLabel: 'Gen',    label: 'Gen Agent Trust Hub', slug: 'agent-trust-hub' },
  { key: 'socket', shortLabel: 'Socket', label: 'Socket',              slug: 'socket' },
  { key: 'snyk',   shortLabel: 'Snyk',   label: 'Snyk',                slug: 'snyk' },
] as const;
```

Adding a provider would need a change to this list and to the table rendering in `buildSecurityLines`, and the closed server side would have to return data under a new key. The server is not part of the repository I read.

**7. Are there existing proposals or discussions about community-led audits?**
The brief points to issue 1552 and an ATR audit integration proposal. I could not read either, so I cannot say what they propose or what the maintainers answered. Web searches did not surface them.

**8. Who maintains the audit integration?**
The code lives in `vercel-labs/skills`, which belongs to Vercel Labs. Recent commit authors for `src/security/audit.ts` are visible in git history, but a commit author is not the same as a designated owner, so no individual is named here. I found no CODEOWNERS file. Who owns the server side is unknown.

**9. What technical and organisational requirements must be met?**
None are documented. Reasonable assumptions, which are not requirements and must be confirmed with maintainers: a stable, public, versioned report format, identity verification of the auditor, coverage of the same skill set the platform lists, an API or data feed, a status mapping onto pass, warn and fail, service reliability, and a correction process.

## Conclusions

* No official integration or submission mechanism was found.
* The right next step is a feature proposal, which is drafted in [FEATURE_REQUEST.md](FEATURE_REQUEST.md). No change to any Skills.sh or Vercel system has been made or attempted.
* Before sending anything, someone with network access should read issue 1552, the Vercel changelog and the live skills.sh pages and correct this note.

## Facts about the existing display that matter for a proposal

* Status values the CLI understands: `pass`, `warn`, `fail`, plus `risk` of `safe`, `low`, `medium`, `high`, `critical`, `unknown`. An audit is treated as flagged when status is warn or fail, alerts are above zero, or risk is medium or higher.
* Audit lookups are only made for repositories GitHub confirms are public, and a failed lookup does not block installation.
* The security lookup fails open by design. Any new source would inherit that behaviour.
