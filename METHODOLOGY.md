# Methodology

How audits in this repository are carried out and rated. Version 0.1, December 2026.

## Principles

1. **Commit specific.** An audit describes one commit SHA. A later commit needs a new audit or a revision.
2. **Static first.** The default method is reading the source. Code from the target is not installed or run. If a future audit uses dynamic analysis, it will say so in `audit.methodology` and `audit.targetCodeExecuted`.
3. **Evidence or it is not a finding.** Every finding points to exact lines at the audited commit, with a permalink and a quoted excerpt.
4. **Say what was not verified.** Claims that could not be checked are recorded as unverified claims, not softened into findings and not dropped.
5. **No claim without support.** A skill is never called malware without evidence of malicious intent or behaviour.

## Steps

1. Pin the commit and confirm it exists.
2. Take an inventory of tracked files and their sizes.
3. Read every file in full. Skills are mostly natural language that an agent will follow, so the text is treated as code.
4. Look for specific patterns: remote code or script execution, installs without pinning, confirmation bypass flags, writes to global configuration, credential or environment access, network egress, data sent to third parties, hidden or encoded content, and places where untrusted text can influence the agent.
5. Search all files for known risky strings, and record the search so it can be repeated.
6. Check compatibility claims against the relevant tool's source when public.
7. Check dependency provenance at a basic level only, such as registry metadata and repository existence. This is not a review of the dependency.
8. Compare with any automated scanner results that are available, and record agreement or disagreement with reasons. If a result cannot be read, say so.
9. Write findings, rate them, and write remediation.
10. A human reviews everything before the status becomes `published`.

## Finding classifications

| Classification | Meaning |
| --- | --- |
| confirmed-vulnerability | Exploitable behaviour shown from the source |
| conditional-risk | Harm is possible only if an outside condition holds |
| insecure-design-pattern | The design weakens safety even without an attacker present |
| informational-observation | A fact worth recording |
| unverified-claim | A claim that could not be checked |

## Severity

Severity combines likelihood and impact, and is stated without regard to how new, small or popular a project is.

| Severity | Rough meaning |
| --- | --- |
| critical | Confirmed, easily triggered, severe impact such as arbitrary code execution or credential theft |
| high | Confirmed or very likely, significant impact |
| medium | Needs a precondition, or has partial mitigation, with meaningful impact |
| low | Narrow conditions or limited impact |
| informational | No direct security impact |

A high or critical overall rating needs at least one confirmed vulnerability. The validator enforces this.

## Confidence

* **high.** The behaviour is plain in the text.
* **medium.** The text supports the finding but part of it depends on something not seen, such as an external page.
* **low.** Based on absence of evidence or on unverified input.

## Verification status

* **verified-in-source.** All facts in the finding are visible in the audited files.
* **partially-verified.** The core is in the files, but some supporting facts come from elsewhere or could not be checked.
* **unverified.** Not checked.

## Things that are not findings

Repository age, number of commits, unsigned commits, stars, and the author's reputation are recorded as provenance facts. They are never counted as vulnerabilities and never raise a rating on their own.

## AI assistance

AI helps read, search, draft and format. It can be wrong. The human auditor reviews every finding against the source, and the status stays `pending-human-verification` until that is done. Each report states this.

## Output formats

* Markdown for people.
* `audit.json`, validated against [schemas/audit.schema.json](schemas/audit.schema.json).
* `audit.sarif`, SARIF 2.1.0, generated from `audit.json` by [scripts/generate_sarif.py](scripts/generate_sarif.py) so the two cannot disagree.

## Limits of this approach

Static reading cannot show how a particular agent will behave, what an external page says at install time, or what a dependency does. Reports list their limitations.
