# Auditor Profile

## Identity

| | |
| --- | --- |
| Name | Kaung Khant Ko |
| Organization | KiiDev Security Research |
| Role | Independent AI Security Researcher |
| GitHub | [kaungkhantko26](https://github.com/kaungkhantko26) |
| Research repository | https://github.com/kaungkhantko26/agent-security-audits |
| Tagline | Securing the Agentic Future. |

## Research focus

* AI agent security
* Prompt injection
* Software supply chain security
* MCP security
* Static source code analysis

## What I am trying to do

* Look at agent skills and tools the way users meet them: as instructions an agent will follow, plus the software those instructions install.
* Put context around automated scanner results, which are useful but often cannot explain why something was flagged.
* Publish findings with enough evidence that anyone can check them.
* Help skill authors fix problems.
* Work toward a way for independent audits to sit next to automated ones, if platform maintainers are open to it. No such arrangement exists today.

## How I work

The full process is in [METHODOLOGY.md](METHODOLOGY.md). In short, I audit one commit at a time, read the whole source, avoid running target code, tie every finding to exact lines, and record what I could not verify.

## Ethical principles

* Be accurate before being impressive. Do not exaggerate severity, and do not call software malicious without evidence.
* Treat project age, popularity and commit signing as context and not as flaws.
* Tell owners first and give them time.
* Correct mistakes in public.
* Do not take payment from, or have a stake in, the projects I audit without saying so.
* Never claim an affiliation, certification or endorsement I do not have.

## Responsible disclosure

See [DISCLOSURE_POLICY.md](DISCLOSURE_POLICY.md).

## Published audit history

| ID | Target | Date | Result | Status |
| --- | --- | --- | --- | --- |
| [KSR-2026-001](audits/2026/KSR-2026-001-lean-agent/README.md) | lean-agent | 2026-12-02 | Medium, no confirmed vulnerability | Pending human verification, owner not yet notified |

This is the first audit. I have no earlier audit history to list.

## Conflict of interest

I have no known financial, employment or personal relationship with the owner of lean-agent or with the owners of Ponytail, Graphify, Ollama or OpenCode, and I received no payment for this audit. If that changes for a future audit, it will be stated in that report. This line is written by the auditor's assistant from the brief and must be confirmed by the auditor before publication.

## Affiliations and credentials

I am not affiliated with Skills.sh, Vercel, Snyk, Socket or Gen. I am not listed as an approved auditor anywhere. I do not list professional certifications here. If I earn any, I will add only ones that can be verified.

## AI-assisted research disclosure

My audits are prepared with AI assistance (Claude by Anthropic). The AI reads source, searches, drafts findings and formats files. I am responsible for what is published. Nothing is final until I have checked each finding against the source myself, and each report states whether that has happened. AI output can be wrong, so errors should be reported through [CONTRIBUTING.md](CONTRIBUTING.md).
