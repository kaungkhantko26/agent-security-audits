#!/usr/bin/env python3
"""Generate audit.sarif (SARIF 2.1.0) from an audit.json file.

audit.json is the source of truth. The SARIF file is derived so the two cannot drift.
Usage: generate_sarif.py audits/2026/KSR-2026-001-lean-agent [--check]
"""
import json
import sys
from pathlib import Path

LEVEL = {"critical": "error", "high": "error", "medium": "warning", "low": "note", "informational": "note"}
SECURITY_SEVERITY = {"critical": "9.5", "high": "8.0", "medium": "5.5", "low": "3.0", "informational": "0.0"}


def build(audit: dict) -> dict:
    target = audit["target"]
    rules, results = [], []
    for f in audit["findings"]:
        rules.append({
            "id": f["id"],
            "name": f["title"].title().replace(" ", "").replace("(", "").replace(")", "").replace("/", ""),
            "shortDescription": {"text": f["title"]},
            "fullDescription": {"text": f["description"]},
            "help": {"text": "Remediation: " + " ".join(f["remediation"])},
            "properties": {
                "classification": f["classification"],
                "confidence": f["confidence"],
                "verificationStatus": f["verificationStatus"],
                "security-severity": SECURITY_SEVERITY[f["severity"]],
                "tags": ["agent-skill", "static-analysis", f["classification"]],
            },
        })
        locations = []
        for e in f["evidence"]:
            if e["kind"] == "source":
                locations.append({
                    "physicalLocation": {
                        "artifactLocation": {"uri": e["path"], "uriBaseId": "TARGET_ROOT"},
                        "region": {
                            "startLine": e["startLine"],
                            "endLine": e["endLine"],
                            "snippet": {"text": e["excerpt"]},
                        },
                    }
                })
        result = {
            "ruleId": f["id"],
            "level": LEVEL[f["severity"]],
            "message": {"text": f"{f['title']}. {f['description']}"},
            "properties": {
                "severity": f["severity"],
                "classification": f["classification"],
                "confidence": f["confidence"],
                "verificationStatus": f["verificationStatus"],
            },
        }
        if locations:
            result["locations"] = locations
        results.append(result)
    return {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [{
            "tool": {"driver": {
                "name": "KiiDev Security Research static review",
                "organization": audit["auditor"]["organization"],
                "version": audit["schemaVersion"],
                "informationUri": audit["auditor"].get("researchRepository", ""),
                "rules": rules,
            }},
            "automationDetails": {"id": audit["auditId"]},
            "versionControlProvenance": [{
                "repositoryUri": target["repository"],
                "revisionId": target["commitSha"],
            }],
            "originalUriBaseIds": {
                "TARGET_ROOT": {"uri": target["repository"] + "/blob/" + target["commitSha"] + "/"}
            },
            "results": results,
            "properties": {
                "auditId": audit["auditId"],
                "auditor": audit["auditor"]["name"],
                "aiAssisted": audit["aiAssistance"]["used"],
                "humanVerification": audit["aiAssistance"]["humanVerification"]["status"],
                "targetCodeExecuted": audit["audit"]["targetCodeExecuted"],
                "overallRisk": audit["overallRisk"]["rating"],
                "note": "Independent AI-assisted static review. Not an official Skills.sh, Snyk or Vercel result.",
            },
        }],
    }


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--check" in sys.argv
    if len(args) != 1:
        print(__doc__)
        return 2
    d = Path(args[0])
    audit = json.loads((d / "audit.json").read_text())
    text = json.dumps(build(audit), indent=2, ensure_ascii=False) + "\n"
    out = d / "audit.sarif"
    if check:
        if not out.exists() or out.read_text() != text:
            print(f"{out} is out of date. Run scripts/generate_sarif.py {d}")
            return 1
        return 0
    out.write_text(text)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
