# Security Report: <skill name> (KSR-<year>-<nnn>)

**Auditor:** Kaung Khant Ko, KiiDev Security Research
**Date:** <YYYY-MM-DD>
**Commit:** `<40 character SHA>`
**Status:** Draft, pending human verification

> This is an AI-assisted assessment that must be verified by the named auditor. It is an independent report and is not an official Skills.sh, Snyk, Socket or Vercel result.

## Checklist before you start

* [ ] The commit SHA exists and is recorded in full.
* [ ] You will not install or run the target.
* [ ] You know where the owner can be reached privately.
* [ ] Conflicts of interest are written down.

## 1. Scope

Files reviewed, with sizes. What is out of scope.

## 2. What the skill does

Plain description. Note anything executable.

## 3. Method

Steps taken, searches run (with the exact command), and external sources checked.

## 4. Result

Counts by severity, overall rating, and the reason for the rating. A high or critical rating needs a confirmed vulnerability.

| ID | Title | Classification | Severity | Confidence | Verification |
| --- | --- | --- | --- | --- | --- |

## 5. Things done well

Be fair to the author.

## 6. Disputed and unverified items

Anything you could not check, including scanner results you could not read.

## 7. Limitations

## 8. Recommended next steps

## 9. Revision history

| Date | Change |
| --- | --- |

---

## Finding template

### F-NN Title

**Severity. Classification. Confidence. Verification status.**

What the text says, with a permalink to the line at the audited commit and a quoted excerpt.

**Preconditions.** What must be true for harm to happen.

**Impact.** What could go wrong, stated honestly.

**Mitigations present.** What the author already did.

**Remediation.** Specific and testable.

## Files to create in the audit folder

`README.md`, `REPORT.md`, `FINDINGS.md`, `EVIDENCE.md`, `REMEDIATION.md`, `DISCLOSURE.md`, `audit.json`, `audit.sarif`. Generate the SARIF file from `audit.json` with `scripts/generate_sarif.py`, add the audit to `registry.json`, and run `scripts/validate.py`.
