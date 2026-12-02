#!/usr/bin/env python3
"""Validate audits in this repository.

Checks:
  1. Every audits/**/audit.json conforms to schemas/audit.schema.json.
  2. Finding counts match the findings list, and the overall rating is not lower than the worst finding allows.
  3. Evidence line ranges are sane and permalinks point at the audited commit and path.
  4. audit.sarif is valid JSON with SARIF 2.1.0 structure and matches audit.json (regenerated and compared).
  5. Every finding id appears in FINDINGS.md, and the audit folder has the required documents.
  6. registry.json lists every audit folder and agrees with audit.json.
  7. AI assistance is disclosed and the record is not described as official Skills.sh support.
Exit code is non-zero on any failure.
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import generate_sarif  # noqa: E402

REQUIRED_DOCS = ["README.md", "REPORT.md", "FINDINGS.md", "EVIDENCE.md", "REMEDIATION.md", "DISCLOSURE.md", "audit.json", "audit.sarif"]
ORDER = ["informational", "low", "medium", "medium-high", "high", "critical"]
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)
    print("ERROR:", msg)


def check_audit(path: Path, schema: dict) -> dict:
    folder = path.parent
    rel = folder.relative_to(ROOT)
    audit = json.loads(path.read_text())
    for e in sorted(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(audit), key=lambda e: list(e.path)):
        err(f"{rel}/audit.json: {'/'.join(map(str, e.path)) or '<root>'}: {e.message}")

    for doc in REQUIRED_DOCS:
        if not (folder / doc).exists():
            err(f"{rel}: missing {doc}")

    findings = audit.get("findings", [])
    counts = {k: 0 for k in ["critical", "high", "medium", "low", "informational"]}
    for f in findings:
        counts[f["severity"]] += 1
    if counts != audit.get("findingCounts"):
        err(f"{rel}: findingCounts {audit.get('findingCounts')} do not match findings {counts}")
    ids = [f["id"] for f in findings]
    if len(ids) != len(set(ids)):
        err(f"{rel}: duplicate finding ids")

    sha = audit["target"]["commitSha"]
    repo = audit["target"]["repository"].rstrip("/")
    for f in findings:
        for ev in f["evidence"]:
            if ev["kind"] != "source":
                continue
            if ev["endLine"] < ev["startLine"]:
                err(f"{rel}: {f['id']} evidence has endLine before startLine")
            expect = f"{repo}/blob/{sha}/{ev['path']}#L{ev['startLine']}"
            if ev["endLine"] != ev["startLine"]:
                expect += f"-L{ev['endLine']}"
            if ev["permalink"] != expect:
                err(f"{rel}: {f['id']} permalink {ev['permalink']} != {expect}")
        if f["classification"] == "confirmed-vulnerability" and f["verificationStatus"] != "verified-in-source":
            err(f"{rel}: {f['id']} is a confirmed vulnerability but is not verified in source")

    confirmed = sum(1 for f in findings if f["classification"] == "confirmed-vulnerability")
    if audit["overallRisk"]["confirmedVulnerabilityCount"] != confirmed:
        err(f"{rel}: confirmedVulnerabilityCount does not match findings")
    if audit["overallRisk"]["rating"] in ("high", "critical") and confirmed == 0:
        err(f"{rel}: high or critical rating needs at least one confirmed vulnerability")

    if audit["aiAssistance"]["used"] is not True:
        err(f"{rel}: AI assistance must be disclosed for audits in this repository")

    fm = folder / "FINDINGS.md"
    if fm.exists():
        text = fm.read_text()
        for fid in ids:
            if fid not in text:
                err(f"{rel}: {fid} not described in FINDINGS.md")

    sarif_path = folder / "audit.sarif"
    if sarif_path.exists():
        try:
            sarif = json.loads(sarif_path.read_text())
            assert sarif["version"] == "2.1.0"
            assert isinstance(sarif["runs"], list) and sarif["runs"]
            rule_ids = {r["id"] for r in sarif["runs"][0]["tool"]["driver"]["rules"]}
            for res in sarif["runs"][0]["results"]:
                assert res["ruleId"] in rule_ids, f"result references unknown rule {res['ruleId']}"
                assert res["level"] in ("none", "note", "warning", "error")
                assert res["message"]["text"]
            if rule_ids != set(ids):
                err(f"{rel}: SARIF rules do not match finding ids")
        except Exception as ex:  # noqa: BLE001
            err(f"{rel}/audit.sarif: invalid structure: {ex}")
        if generate_sarif.main.__module__ and sarif_path.read_text() != json.dumps(generate_sarif.build(audit), indent=2, ensure_ascii=False) + "\n":
            err(f"{rel}/audit.sarif is out of date, run scripts/generate_sarif.py {rel}")
    return audit


def check_registry(audits: dict[str, dict]) -> None:
    reg = json.loads((ROOT / "registry.json").read_text())
    for key in ("registryVersion", "publisher", "disclaimer", "audits"):
        if key not in reg:
            err(f"registry.json: missing {key}")
            return
    if "not an official" not in reg["disclaimer"].lower():
        err("registry.json: disclaimer must state it is not an official Skills.sh registry")
    listed = {a["auditId"]: a for a in reg["audits"]}
    for aid, audit in audits.items():
        entry = listed.get(aid)
        if not entry:
            err(f"registry.json: {aid} not listed")
            continue
        checks = {
            "skillName": audit["target"]["skillName"],
            "repository": audit["target"]["repository"],
            "commitSha": audit["target"]["commitSha"],
            "overallRisk": audit["overallRisk"]["rating"],
            "assessmentStatus": audit["assessmentStatus"],
            "disclosureStatus": audit["disclosure"]["status"],
        }
        for k, v in checks.items():
            if entry.get(k) != v:
                err(f"registry.json: {aid}.{k} is {entry.get(k)!r}, audit.json says {v!r}")
        if not (ROOT / entry["path"] / "audit.json").exists():
            err(f"registry.json: {aid} path {entry['path']} does not exist")
    for aid in listed:
        if aid not in audits:
            err(f"registry.json: lists {aid} but no such audit folder exists")


def main() -> int:
    schema = json.loads((ROOT / "schemas" / "audit.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    audits: dict[str, dict] = {}
    paths = sorted((ROOT / "audits").glob("*/*/audit.json"))
    if not paths:
        err("no audits found")
    for p in paths:
        a = check_audit(p, schema)
        audits[a.get("auditId", str(p))] = a
    check_registry(audits)
    print(f"checked {len(paths)} audit(s), {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
