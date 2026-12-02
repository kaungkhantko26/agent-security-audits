# Changelog

All notable changes to this repository. Dates are UTC.

## Unreleased

### Added

* Repository structure, policies and profile: README, AUDITOR, METHODOLOGY, DISCLOSURE_POLICY, SECURITY, CONTRIBUTING.
* Draft audit format `0.1.0`: `schemas/audit.schema.json`, `registry.json`.
* Validator and SARIF generator in `scripts/`, and the `validate-audits` GitHub Actions workflow.
* Audit template.
* KSR-2026-001, lean-agent at commit `d00dfdd`, with report, findings, evidence, remediation, disclosure record, `audit.json` and `audit.sarif`. Status: pending human verification.
* Independent audit badges.
* Research notes and a proposal for independent auditor support on Skills.sh, marked as a proposal.

## Format history

| Version | Date | Notes |
| --- | --- | --- |
| 0.1.0 | 2026-12-02 | First draft of the audit format. Not an official Skills.sh format. |
