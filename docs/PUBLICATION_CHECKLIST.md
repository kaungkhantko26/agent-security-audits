# Publication checklist

Nothing here has been done. Each item needs your decision.

## A. Before anything is pushed

* [ ] Read every file in `audits/2026/KSR-2026-001-lean-agent/` yourself. Check each finding against the source at commit `d00dfdd`.
* [ ] Open the Snyk page for lean-agent on Skills.sh, copy each finding code, and update F-11 with your position.
* [ ] Decide whether the overall rating of **Medium** is right. The original brief expected Medium to High, and the evidence supported Medium. Change `overallRisk` in `audit.json` if you disagree and give a reason.
* [ ] Confirm the conflict-of-interest sentence in `AUDITOR.md` is true for you.
* [ ] Confirm the contact route and the security reporting route in `SECURITY.md`.
* [ ] Run `python3 scripts/validate.py` and check it passes.
* [ ] Check that no secrets, tokens or personal details are in any file. The files in `drafts/` are git ignored and stay local.

## B. Private disclosure first

* [ ] Check whether lean-agent has private vulnerability reporting, a security policy, or a contact on the maintainer's profile.
* [ ] Send `drafts/A_owner_disclosure.md`, edited, privately.
* [ ] Note the date in `DISCLOSURE.md` and `audit.json` (`ownerNotifiedAt`, `publicAfter`).

## C. Publish the repository

* [ ] Push `feat/independent-security-audit-registry` to your repository.
* [ ] Open the pull request using `drafts/PR_DESCRIPTION.md`. Your repository has no commits on the remote yet, so the first merge will need a base branch. Decide whether to push to `main` directly or create a base first.
* [ ] After merge, check that the links in `registry.json`, `audit.json` and the badge README resolve.
* [ ] Only after the owner response window, change `assessmentStatus` to `published` and `humanVerification.status` to `completed`, regenerate the SARIF file, and update `registry.json`.
* [ ] Enable GitHub private vulnerability reporting on the repository.

## D. Skills.sh outreach

* [ ] Read issue 1552, the Vercel changelog and the live skills.sh pages. Correct `docs/skills-sh-integration/RESEARCH.md` if anything differs.
* [ ] Complete the bracketed parts of `FEATURE_REQUEST.md`.
* [ ] Post the public request. Send `drafts/B_skills-sh_outreach.md` only if you want a direct message too.
* [ ] Do not display the badge as if it changed Skills.sh.

## E. Afterwards

* [ ] Reply to maintainers and owners promptly, and record outcomes in `CHANGELOG.md`.
* [ ] Re-review if the owner pushes a fix.
