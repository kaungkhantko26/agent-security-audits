# Agent Security Audits

Independent security research on AI agent skills, MCP servers and the software supply chain around them, by Kaung Khant Ko of KiiDev Security Research.

*Securing the Agentic Future.*

This repository publishes commit-specific audit reports in a human readable form, together with a machine readable record and a SARIF file for each one. Every report is AI-assisted and is subject to human verification by the named auditor.

## Independence notice

This is a personal research project. It is not affiliated with, endorsed by or certified by Skills.sh, Vercel, Snyk, Socket or Gen. Nothing published here changes what Skills.sh displays. The JSON format in [schemas/audit.schema.json](schemas/audit.schema.json) is a community draft, and Skills.sh does not currently document support for it. See [docs/skills-sh-integration/RESEARCH.md](docs/skills-sh-integration/RESEARCH.md) for what the official sources do and do not say.

## Audits

| ID | Skill | Commit | Risk | Status | Report |
| --- | --- | --- | --- | --- | --- |
| KSR-2026-001 | [lean-agent](https://github.com/thelapyae/lean-agent) | `d00dfdd` | Medium | Remediation recommended, pending human verification | [Report](audits/2026/KSR-2026-001-lean-agent/REPORT.md) |

The machine readable index is [registry.json](registry.json).

## Repository layout

| Path | Purpose |
| --- | --- |
| `audits/<year>/<id>-<name>/` | One folder per audit with report, findings, evidence, remediation, disclosure, `audit.json` and `audit.sarif` |
| `schemas/audit.schema.json` | JSON Schema for `audit.json` |
| `templates/audit-template.md` | Starting point for a new audit |
| `scripts/` | Validator and the SARIF generator |
| `badges/` | Independent audit badges |
| `docs/skills-sh-integration/` | Research, proposal and concept UI for a possible Skills.sh integration |
| `registry.json` | Index of published audits |

## Documents

* [AUDITOR.md](AUDITOR.md) for who I am and how I work
* [METHODOLOGY.md](METHODOLOGY.md) for how audits are done and rated
* [DISCLOSURE_POLICY.md](DISCLOSURE_POLICY.md) for how findings reach owners
* [SECURITY.md](SECURITY.md) for reporting problems with this repository or a report
* [CONTRIBUTING.md](CONTRIBUTING.md) for corrections and disputes
* [CHANGELOG.md](CHANGELOG.md)

## Validating locally

```bash
python3 -m pip install jsonschema
python3 scripts/validate.py
```

The same check runs in GitHub Actions on every pull request that touches an audit, the schema, the registry or the scripts.

## Badges

Each published audit can be linked with a badge. See [badges/README.md](badges/README.md). Badges are independent and say so on their face.

## Licence

MIT, see [LICENSE](LICENSE). Quoted excerpts from audited repositories remain under those repositories' own licences and are used for security analysis and commentary.
