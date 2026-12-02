# Security Policy

## What this covers

This policy is about this repository: the reports, the schema, the scripts and the workflow. It is not the place to report a vulnerability in a skill I have audited. Those go to the skill's own maintainers.

## Reporting a problem

Please report any of the following privately:

* A security problem in the scripts or workflow in this repository.
* A report that exposes a secret, personal data or an unfixed vulnerability that should not be public.
* A suspected forged or altered report that uses my name.

Use GitHub's private vulnerability reporting on this repository (Security tab, Report a vulnerability). If that is not available, open an issue that says only that you need a private contact, with no technical detail, and I will reply there.

I aim to acknowledge within 7 days. This is a single person project, so please be patient.

## Factual errors in a report

If you think a finding is wrong, outdated or unfair, use the dispute route in [CONTRIBUTING.md](CONTRIBUTING.md). You do not need to treat it as a security report.

## Verifying that a report is mine

A genuine report lives in this repository under github.com/kaungkhantko26, is listed in [registry.json](registry.json), and has a matching `audit.json`. Reports are not signed today. Do not trust a copy hosted anywhere else without checking it against this repository's commit history.

## Supported versions

Only the default branch is maintained.
