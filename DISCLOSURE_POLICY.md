# Disclosure Policy

How findings are shared with the owners of audited skills. Version 0.1.

## Goals

Give owners a fair chance to fix problems, and give users accurate information in a reasonable time.

## Process

1. **Verify.** I review the report before anything leaves my hands.
2. **Private notice.** I contact the owner privately, using GitHub private vulnerability reporting if it exists, or another channel the owner publishes. The notice names the commit, summarises the findings and offers help.
3. **Response window.**
   * Confirmed vulnerabilities: 90 days from the notice, shorter if the problem is already being exploited or is easy to fix and the owner agrees.
   * Design weaknesses and conditional risks with no confirmed vulnerability: 30 days.
4. **Extension.** I will extend the window if the owner is actively working on a fix and asks in good faith.
5. **Publication.** After the window, or after the fix, I publish the report. If the owner has not replied, I publish after the window and record that the notice went unanswered.
6. **Owner response.** If the owner sends a response, I link it from the report. If they dispute a finding with evidence, I correct or withdraw it.
7. **Re-review.** After a fix I read the new commit and record the result against the original findings.

## No owner contact possible

If there is no way to reach an owner privately, I open a public issue that asks for a contact and contains no technical detail. If there is still no reply after the window, I publish.

## What I will not do

* Publish working exploits or secrets.
* Test a live service without permission.
* Run or install the audited code on someone else's behalf.
* Ask for payment, or tie disclosure to any commercial offer.
* Threaten to publish in order to get a reaction.

## Findings that are public already

When a finding only restates what is plainly visible in a public repository and no confirmed vulnerability is involved, the window can be short, but I still send the private notice first as a courtesy.

## Third parties

When a report concerns how a platform such as Skills.sh displays or scores skills, I tell the platform maintainers, using their public channels.

## Corrections

Reports carry a revision history. Errors are fixed in the open and noted in [CHANGELOG.md](CHANGELOG.md).
