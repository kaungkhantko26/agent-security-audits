# Contributing

This is a one person research repository, but corrections are welcome and taken seriously.

## Report an error or dispute a finding

Open an issue titled `Dispute: <audit id> <finding id>`. Please include:

* the audit ID and finding ID
* what you think is wrong
* evidence, such as a commit, a line, or documentation

Skill owners get priority. A dispute will be answered in the issue, and the report will be corrected, annotated or withdrawn depending on the evidence. The outcome is recorded in the report's revision history and in [CHANGELOG.md](CHANGELOG.md).

## Report a fix

If you have fixed an issue, open an issue with the new commit SHA. I will read that commit and record the result as a re-review. A finding is only marked fixed after the new text has been read.

## Suggest changes to the schema or method

Open an issue before a pull request. Format changes should keep `schemaVersion` honest: breaking changes bump the major version.

## Pull requests

* Keep each pull request focused.
* Run `python3 scripts/validate.py` and make sure it passes.
* If you change `audit.json`, regenerate the SARIF file: `python3 scripts/generate_sarif.py <audit folder>`.
* Do not add audits written by someone else under my name. Other researchers are welcome to use the schema in their own repositories.
* Do not include secrets, exploit code or personal data.

## Code of conduct

Be civil and stick to the evidence. Personal attacks on skill authors or on me will be removed.
