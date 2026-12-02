# Findings: KSR-2026-001

All references are to commit `d00dfdd3819de93c6a0eb797f6d5ece81fee418d` of https://github.com/thelapyae/lean-agent. Line links are permalinks to that commit.

Classification terms:

* **Confirmed vulnerability.** Exploitable behaviour demonstrated from the source. None were found.
* **Conditional security risk.** Harm is possible only if an outside condition holds.
* **Insecure design pattern.** The design weakens safety even if nothing has gone wrong yet.
* **Informational observation.** A fact worth recording.
* **Unverified claim.** Something stated by someone, or implied by the source, that could not be checked.

---

## F-01 Unpinned third party dependency installation

**Medium. Insecure design pattern. Confidence high. Verified in source.**

The setup guide installs Ponytail from a GitHub URL with no tag or commit ([setup.md L11](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L11)), Graphify from PyPI with no version ([L12](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L12)), Ollama through Homebrew or WinGet with no version ([L16](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L16)), and models by tag ([L20](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L20)).

**Precondition.** A user runs setup and an upstream project is compromised or changes between the audit and the install.

**Impact.** The user receives whatever upstream publishes at that moment. Ponytail is itself a skill, so its content becomes agent instructions in the global skill directory.

**Remediation.** Pin to reviewed versions and record which versions were reviewed.

---

## F-02 Automatic installation with confirmation suppression

**Medium. Insecure design pattern. Confidence high. Verified in source.**

SKILL.md tells the agent to "automatically install missing dependencies" ([L10](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/SKILL.md#L10)), setup.md treats the request as consent ([L3](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L3)), and the Ponytail command ends in `-y` ([L11](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L11)).

In the Skills CLI source inspected for this audit, the final "Proceed with installation?" prompt is skipped when `-y` is set. A Skills.sh risk note for the installed skill is still printed, but it no longer stops anything.

**Mitigation present.** The guide says to follow the host's permission prompts, which may still gate the command.

**Remediation.** Drop `-y`, and ask for one itemised approval before installing.

---

## F-03 Persistent modification of global agent instructions

**Medium. Insecure design pattern. Confidence high. Verified in source.**

Setup writes a Lean Agent section into `~/.codex/AGENTS.md` or `~/.claude/CLAUDE.md` ([setup.md L36](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L36), [SKILL.md L10](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/SKILL.md#L10)). These files load in every later session. The guide asks the agent to inspect the diff afterwards, not to get approval first.

**Impact.** A single bad write persists across projects and is easy to miss.

**Mitigations present.** One marked section, read before write, existing rules preserved, conflicts reported, final diff inspected.

**Remediation.** Default to the project file, show the exact text first, ship the text as a fixed block, and back up the file.

---

## F-04 Indirect prompt injection exposure

**Medium. Conditional risk. Confidence medium. Partially verified.**

The skill points the agent at outside content that can contain instructions: official install pages ([setup.md L16](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L16)), a third party skill that becomes part of the agent's instructions ([L11](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L11)), and page, DOM and OCR text ([SKILL.md L14](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/SKILL.md#L14)). No line says that such text is untrusted.

Partially verified because the contents of those external pages were not read in this audit, so the audit shows the exposure and not an actual injection.

**Remediation.** State that external text is data, list the commands setup may run, and prefer pinned documentation.

---

## F-05 Unverified browser reference (Ardia)

**Informational. Unverified claim. Confidence low. Unverified.**

[setup.md L32](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L32) recommends "Ardia". One standard web search found no such product. This could be a niche tool or a typo. The line does not tell the agent to install it, so no impact is established.

**Remediation.** Link to the project or use a generic description.

---

## F-06 Local Ollama service management

**Low. Conditional risk. Confidence medium. Verified in source.**

The guide starts `ollama serve` on `127.0.0.1:11434` as a background process and reuses a server that answers there ([setup.md L18](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L18)). Loopback binding and avoiding system wide startup are good. The gap is that a check against `127.0.0.1` does not show how an existing server was configured, and Ollama's API has no authentication.

**Remediation.** Confirm the listener before reuse, say how to stop what was started, and note that the API is local and unauthenticated.

---

## F-07 Remote installer execution delegated to external instructions

**Low. Conditional risk. Confidence medium. Partially verified.**

A text search of every tracked file for `curl`, `wget`, `iex`, `invoke-webrequest`, pipe to shell, `sudo`, `eval` and `base64` returned nothing, so the skill does not itself pipe a download into a shell. It does tell the agent to follow the official uv and Ollama instructions ([setup.md L12](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L12), [L16](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L16)). Those pages were not reachable during the audit, so whether they recommend a remote script is not verified.

**Remediation.** Prefer pinned package manager routes and require separate approval before running any downloaded script.

---

## F-08 Hosted worker data handling

**Low. Conditional risk. Confidence medium. Partially verified.**

Hosted delegation is opt in and constrained ([setup.md L26](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/references/setup.md#L26), [SKILL.md L16](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/skills/lean-agent/SKILL.md#L16)). Sanitized is not defined. The provider's retention and training terms, the meaning of `--archived`, and the model identifier were not verified.

**Remediation.** Define sanitized, show the user the prompt before sending, and link the provider terms.

---

## F-09 Skills CLI argument compatibility

**Informational. Confidence high. Partially verified.**

The command in [README.md L8](https://github.com/thelapyae/lean-agent/blob/d00dfdd3819de93c6a0eb797f6d5ece81fee418d/README.md#L8) uses `--skill`, `-g` and `-a` with several values. The CLI source at the inspected commit declares those options, with `agent` and `skill` as list options, and defines the agent IDs `claude-code` and `codex`. No incompatibility was found. Commands were not executed, hence partially verified.

---

## F-10 Repository provenance

**Informational. Confidence high. Verified in source.**

One unsigned commit dated 2026-12-02, MIT licence. The PyPI project `graphifyy` lists the Graphify-Labs/graphify repository, and the Ponytail and Graphify repositories exist. The doubled y in `graphifyy` is unusual, and the audit did not confirm that upstream documents that exact name.

Repository age, an unsigned commit and low popularity are not vulnerabilities and did not affect any rating.

---

## F-11 Disputed automated classification (Snyk CRITICAL / FAIL)

**Informational. Unverified claim. Confidence low. Unverified.**

The Snyk verdict was supplied with the brief and could not be retrieved. This audit therefore takes no position on it. The five files contain no obfuscation, encoded payloads, credential access or data exfiltration, and the patterns in F-01 to F-04 are ones scanners often flag. A human must read Snyk's findings and answer each one before publication.
