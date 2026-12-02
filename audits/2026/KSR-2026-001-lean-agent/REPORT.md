# Security Report: lean-agent (KSR-2026-001)

**Auditor:** Kaung Khant Ko, KiiDev Security Research
**Date:** 2026-12-02
**Commit:** `d00dfdd3819de93c6a0eb797f6d5ece81fee418d`
**Status:** Draft, pending human verification

> This is an AI-assisted assessment. The named auditor is responsible for it and must verify it before it is treated as final. It is an independent report and is not an official Skills.sh, Snyk, Socket or Vercel result.

## 1. Scope

The review covers the five files tracked at the audited commit:

* `README.md`
* `LICENSE`
* `skills/lean-agent/SKILL.md`
* `skills/lean-agent/references/setup.md`
* `skills/lean-agent/scripts/vision-ocr.swift`

That is about 11.7 KB of text. The repository has a single commit.

Out of scope: the behaviour of Ponytail, Graphify, Ollama, OpenCode, Tesseract and any model the skill installs, and any later commit.

## 2. What the skill does

Lean Agent is a set of instructions for Codex or Claude Code. When a user asks for setup, the agent inventories the machine, installs missing tools (Ponytail, Graphify, a local Ollama model, OCR), starts a local model server, and merges a short policy into the user's agent instruction file. After setup, the policy tells the agent to prefer text over screenshots, keep changes small, and verify results.

The only executable file is a 23 line Swift helper that runs Apple's Vision text recognition on one image path and prints the result. It makes no network calls and runs no other programs.

## 3. Method

1. Read every tracked file in full.
2. Searched all files for remote installers and obfuscation patterns (curl, wget, iex, pipe to shell, sudo, eval, base64). No matches.
3. Checked the Skills CLI source (vercel-labs/skills, commit `e097e34892e30a76539f93a228a84a321321c2f7`) to confirm the install command options and what `-y` skips.
4. Checked basic dependency provenance with public PyPI metadata and `git ls-remote`.
5. Recorded each issue with an exact line reference, a classification, a confidence level and a verification status.

No code from the target was installed or executed. The target repository was only cloned read-only and read as text.

## 4. Result

| Rating | Count |
| --- | --- |
| Confirmed vulnerability | 0 |
| Critical or high | 0 |
| Medium | 4 |
| Low | 3 |
| Informational | 4 |

**Overall risk: Medium.**

The brief that commissioned this audit expected Medium to High. After reading the source, the evidence supports Medium. Nothing is exploitable on its own. Every medium issue needs a precondition such as a compromised upstream or injected text, and each has partial mitigation. The impact if those conditions were met is high, which is why this is a firm recommendation to fix and not a note.

### How the findings fit together

The four medium findings form one chain. An agent is told to install unpinned software (F-01) without a confirmation step (F-02), some of it being another skill that will be loaded as instructions, while it also follows external pages (F-04), and finally it saves persistent instructions in a global file (F-03). A compromise at any upstream point could reach every later session. This is a description of how the design could be abused, not evidence that it has been.

### Findings

| ID | Title | Classification | Severity | Confidence | Verification |
| --- | --- | --- | --- | --- | --- |
| F-01 | Unpinned third party dependency installation | Insecure design pattern | Medium | High | Verified in source |
| F-02 | Automatic installation with confirmation suppression | Insecure design pattern | Medium | High | Verified in source |
| F-03 | Persistent modification of global agent instructions | Insecure design pattern | Medium | High | Verified in source |
| F-04 | Indirect prompt injection exposure | Conditional risk | Medium | Medium | Partially verified |
| F-05 | Unverified browser reference (Ardia) | Unverified claim | Informational | Low | Unverified |
| F-06 | Local Ollama service management | Conditional risk | Low | Medium | Verified in source |
| F-07 | Remote installer execution delegated to external instructions | Conditional risk | Low | Medium | Partially verified |
| F-08 | Hosted worker data handling | Conditional risk | Low | Medium | Partially verified |
| F-09 | Skills CLI argument compatibility | Informational observation | Informational | High | Partially verified |
| F-10 | Repository provenance | Informational observation | Informational | High | Verified in source |
| F-11 | Disputed automated classification (Snyk) | Unverified claim | Informational | Low | Unverified |

Details are in [FINDINGS.md](FINDINGS.md).

## 5. Things done well

The skill has real safeguards, and the report should not hide that:

* It says that an explanation or audit request must not install anything.
* The model server is bound to loopback and system wide startup changes are discouraged.
* Hosted workers are opt in, with tools denied and secrets and screenshots excluded.
* Screenshots are processed locally, cleaned up with a trap, and not uploaded without asking.
* The instruction file edit uses one marked section, reads the file first and preserves the user's rules.
* The one script is small and does exactly what its name says.

## 6. Disputed and unverified items

* **Snyk CRITICAL / FAIL.** The auditor could not retrieve Snyk's findings, so this report neither supports nor rejects that verdict. See F-11. A human should read the Snyk page and respond to each item before publication.
* **Ardia.** The browser named in setup.md could not be identified (F-05).
* **Repository age, an unsigned single commit and low popularity** are recorded in F-10 only as facts. They are not treated as vulnerabilities and did not change any rating.
* **Malware.** No evidence of malware was found, and nothing in this report should be read as calling the skill malicious.

## 7. Limitations

See `limitations` in [audit.json](audit.json). The main ones: static analysis only, five files only, external sites unreachable from the audit environment, and AI assistance with human verification pending.

## 8. Recommended next steps for the skill owner

1. Remove `-y` and pin Ponytail, Graphify, Ollama and model versions (F-01, F-02).
2. Make global instruction edits opt in, show the text first, and prefer the project file (F-03).
3. Add a short rule that external text is data and not instructions (F-04).
4. Tidy up the smaller items in [REMEDIATION.md](REMEDIATION.md).

## 9. Revision history

| Date | Change |
| --- | --- |
| 2026-12-02 | First draft, status pending human verification |
