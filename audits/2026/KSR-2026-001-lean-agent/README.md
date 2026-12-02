# KSR-2026-001: lean-agent

Independent, AI-assisted static security review of the `lean-agent` skill.

| Field | Value |
| --- | --- |
| Auditor | Kaung Khant Ko, KiiDev Security Research |
| Target | https://github.com/thelapyae/lean-agent |
| Skill listing | https://skills.sh/thelapyae/lean-agent/lean-agent |
| Audited commit | `d00dfdd3819de93c6a0eb797f6d5ece81fee418d` |
| Audit date | 2026-12-02 |
| Method | Static source code analysis. Nothing from the target was installed or run. |
| Overall risk | Medium |
| Status | Remediation recommended. Pending human verification by the auditor. |
| Disclosure | Drafted, owner not yet contacted |

## Result in one paragraph

No confirmed vulnerability and no sign of malicious behaviour was found in the five tracked files. The review did find four medium rated design issues that combine into a meaningful supply chain concern: setup installs unpinned third party software, suppresses a confirmation prompt with `-y`, writes persistent instructions into the user's global agent configuration, and sends the agent to external pages whose text it may follow. Three low rated and four informational items are also recorded.

## AI assistance

This assessment was prepared with AI assistance and has not yet been verified line by line by the human auditor. Treat it as a draft until `assessmentStatus` in `audit.json` reads `published`.

## Files

* [REPORT.md](REPORT.md) for the full report
* [FINDINGS.md](FINDINGS.md) for each finding in detail
* [EVIDENCE.md](EVIDENCE.md) for source references and how to reproduce the checks
* [REMEDIATION.md](REMEDIATION.md) for suggested fixes in priority order
* [DISCLOSURE.md](DISCLOSURE.md) for the disclosure record
* [audit.json](audit.json) for the machine readable record
* [audit.sarif](audit.sarif) for SARIF 2.1.0 output

## Badge

```markdown
[![KiiDev audit KSR-2026-001: Remediation Recommended](../../../badges/ksr-2026-001-lean-agent.svg)](REPORT.md)
```

Replace the relative paths with absolute URLs once the report is published. This badge is independent and is not an official Skills.sh, Snyk or Vercel result. Publishing it does not change Skills.sh.
