# Evidence: KSR-2026-001

Everything here can be reproduced by reading text. Do not run anything from the target to check it.

## 1. Source of the audited code

* Repository: https://github.com/thelapyae/lean-agent
* Commit: `d00dfdd3819de93c6a0eb797f6d5ece81fee418d`
* The commit was the repository head and its only commit on 2026-12-02.
* Tracked files (`git ls-files`): `LICENSE`, `README.md`, `skills/lean-agent/SKILL.md`, `skills/lean-agent/references/setup.md`, `skills/lean-agent/scripts/vision-ocr.swift`

To read the files without executing them:

```bash
git clone https://github.com/thelapyae/lean-agent
cd lean-agent
git checkout d00dfdd3819de93c6a0eb797f6d5ece81fee418d
cat -n skills/lean-agent/references/setup.md
```

## 2. Quoted source lines

The `excerpt` fields in [audit.json](audit.json) were compared with the files and all matched. The key lines:

| Finding | File and line | Text |
| --- | --- | --- |
| F-01, F-02, F-04 | setup.md L11 | `npx skills add https://github.com/DietrichGebert/ponytail --skill ponytail -g -a codex -y` |
| F-01, F-07 | setup.md L12 | `uv tool install graphifyy` or `pipx install graphifyy`, and the official uv instructions |
| F-01, F-04, F-07 | setup.md L16 | `brew install ollama`, and "follow the official OS instructions" |
| F-02 | setup.md L3 | "An explicit setup request starts installation of missing dependencies." |
| F-02, F-03 | SKILL.md L10 | "automatically install missing dependencies", "merge a short policy into the active agent's user instructions" |
| F-03 | setup.md L36 | the global instruction file paths |
| F-04 | SKILL.md L14 | "Prefer targeted DOM, accessibility, CLI, or log output." |
| F-05 | setup.md L32 | "Prefer Ardia or another installed browser's text and accessibility interface." |
| F-06 | setup.md L18 | `OLLAMA_HOST=127.0.0.1:11434` |
| F-08 | setup.md L26, SKILL.md L16 | hosted worker rules |
| F-09 | README.md L8 | the documented install command |

## 3. Absence check for remote installers

Run inside the clone, case insensitive:

```bash
grep -rniE "curl|wget|iex|invoke-webrequest|\| *(ba)?sh|sudo|eval|base64" . --exclude-dir=.git
```

Result on 2026-12-02: no output.

## 4. Skills CLI checks (F-02, F-09)

Repository: https://github.com/vercel-labs/skills, commit `e097e34892e30a76539f93a228a84a321321c2f7`, package version 1.10.0.

* `src/commands/add/add.ts` declares `global` with short `g`, `yes` with short `y`, `agent` as a list with short `a`, and `skill` as a list with short `s`.
* In the same file, the prompt "Proceed with installation?" is only asked `if (!options.yes)`. A security note is shown before it, and the audit fetch is advisory and fails open.
* `src/agents/definitions.ts` defines `claude-code` and `codex`.

## 5. Dependency provenance (F-10)

* `https://pypi.org/pypi/graphifyy/json` on 2026-12-02: version 0.9.124, 290 releases, repository link `https://github.com/Graphify-Labs/graphify`.
* `git ls-remote` succeeded for `https://github.com/DietrichGebert/ponytail` and `https://github.com/Graphify-Labs/graphify`.
* `https://pypi.org/pypi/graphify/json` returned no project.

These show the names resolve to real projects. They are not a review of those projects.

## 6. Web search for Ardia (F-05)

One standard web search on 2026-12-02 for the name together with browser and accessibility terms found no matching product. This is absence of evidence and not proof that nothing exists.

## 7. What could not be retrieved

* skills.sh pages, including the lean-agent page and its Snyk, Socket and Gen detail pages.
* vercel.com pages.
* The text of the external installation pages named in setup.md.

These were blocked by the network policy of the audit environment. The Snyk result in F-11 is therefore taken from the brief and is unverified.
