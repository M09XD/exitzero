<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img src="./assets/hero-dark.svg" alt="exitzero: Say exitzero. Prove the work. Ship the smallest diff." width="100%" />
  </picture>

  <p>
    <a href="https://github.com/M09XD/exitzero/actions/workflows/verify.yml"><img src="https://github.com/M09XD/exitzero/actions/workflows/verify.yml/badge.svg" alt="verify workflow" /></a>
    <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square" alt="MIT license" /></a>
    <a href="https://agentskills.io/specification"><img src="https://img.shields.io/badge/Agent_Skills-spec-1a7f37.svg?style=flat-square" alt="Agent Skills compatible" /></a>
    <a href="https://agent-plugins.org/specification"><img src="https://img.shields.io/badge/Agent_Plugins-v1.1.0-1a7f37.svg?style=flat-square" alt="Agent Plugins v1.1.0" /></a>
    <img src="https://img.shields.io/badge/python-3.9%2B_stdlib-3776ab.svg?style=flat-square" alt="Python 3.9+ stdlib only" />
    <img src="https://img.shields.io/badge/dependencies-0-2ea043.svg?style=flat-square" alt="Zero external dependencies" />
  </p>

  <p>
    <a href="#demo">Demo</a> ·
    <a href="#how-it-works">How It Works</a> ·
    <a href="#install">Install</a> ·
    <a href="#skills">Skills</a> ·
    <a href="#verify-locally">Verify</a> ·
    <a href="#scope-and-boundaries">Boundaries</a> ·
    <a href="#credits">Credits</a>
  </p>
</div>

---

AI made generating plausible output nearly free while verification stayed expensive. Put `exitzero` in any prompt and the agent runs all six bundled disciplines proportionally: security and reversibility gating, evidence grounding, minimal-change planning, harness and test gating, live surface checks, fresh review, and a Proof Bundle report.

Works across Claude Code, Cursor / Grok Build, Codex, Gemini CLI, OpenCode, Copilot CLI, and raw LLM system prompts. Zero external dependencies.

## Demo

<p align="center">
  <img src="./assets/demo.gif" alt="Terminal demo showing exitzero workflow and real verify.py --release and unittest EXIT 0 output" width="900" />
</p>

<p align="center"><sub>Illustrates the <code>exitzero</code> prompt flow alongside verbatim output captured from <code>python3 scripts/verify.py --release</code> and <code>python3 -m unittest discover -s tests -v</code>.</sub></p>

## How It Works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pipeline-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/pipeline-light.svg" />
    <img src="./assets/pipeline-dark.svg" alt="Six-phase exitzero execution pipeline from Phase 0 Gate to Phase 5 Proof Bundle" width="100%" />
  </picture>
</p>

Include `exitzero` (any case, `/exitzero`, or `$exitzero`) in a prompt. Inapplicable phases are skipped explicitly in one line rather than turning simple tasks into ceremony.

## Install

> Note: CLI and marketplace install commands resolve once `https://github.com/M09XD/exitzero` is public on GitHub.

**Universal (`npx skills` CLI)**

```bash
npx skills add M09XD/exitzero

# Or install only the self-contained umbrella trigger skill
npx skills add M09XD/exitzero --skill exitzero
```

**Claude Code**

```text
/plugin marketplace add M09XD/exitzero
/plugin install exitzero@exitzero-marketplace
```

**Cursor / Grok Build**

Open Plugins and install from `https://github.com/M09XD/exitzero` (manifest at `.cursor-plugin/plugin.json`).

**Manual Copy (Gemini CLI, Codex, OpenCode, or raw system prompt)**

Copy `skills/exitzero/` (or all of `skills/`) into your client's skills directory (for example `.agents/skills/`). When pasting into a raw LLM system prompt, [`skills/exitzero/SKILL.md`](./skills/exitzero/SKILL.md) stands on its own.

## Skills

| Skill | Responsibility |
| :--- | :--- |
| [`exitzero`](./skills/exitzero/SKILL.md) | **Umbrella trigger:** say `exitzero` to run all six disciplines end-to-end on any task. |
| [`verify-first`](./skills/verify-first/SKILL.md) | Inverse Trust Pyramid enforcement, real-surface proof, fresh review, and Proof Bundles. |
| [`create-verify-harness`](./skills/create-verify-harness/SKILL.md) | One canonical verify command plus a Launch, Doctor, Drive, Evidence, and Cleanup map. |
| [`minimal-change`](./skills/minimal-change/SKILL.md) | Smallest complete diff, narration-slop cleanup, and PR/code review checklist. |
| [`test-gate`](./skills/test-gate/SKILL.md) | Four-question gate for new tests and read-only `R/F/C/D` suite audits. |
| [`evidence-synthesis`](./skills/evidence-synthesis/SKILL.md) | Source-cited decisions, actions, dependencies, risks, and open questions from raw records. |
| [`skill-security-gate`](./skills/skill-security-gate/SKILL.md) | Static scan plus 9-point semantic and license review (`APPROVE`, `CAUTION`, `REJECT`). |

### Situation Router

| You Want To | Start With | Next |
| :--- | :--- | :--- |
| Apply the full workflow automatically | `exitzero` | Runs relevant phases proportionally |
| Build or fix something and prove it works | `verify-first` | `minimal-change` (fresh reviewer) |
| Add local + CI verification to a repo | `create-verify-harness` | `test-gate` |
| Review a bloated or risky PR diff | `minimal-change` | `test-gate` |
| Clean up flaky or redundant tests | `test-gate` | `verify-first` |
| Synthesize transcripts, logs, or PR threads | `evidence-synthesis` | `verify-first` |
| Vet a downloaded skill or plugin safely | `skill-security-gate` | Install only on `APPROVE` |

## Why Verification-First

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/trust-pyramid-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/trust-pyramid-light.svg" />
    <img src="./assets/trust-pyramid-dark.svg" alt="The Inverse Trust Pyramid: deterministic layers 1 through 6 below probabilistic prose layer 7" width="100%" />
  </picture>
</p>

Prose instructions are probabilistic. Types, static checks, boundary tests, and one shared CI gate fail deterministically every time. Whenever a mistake repeats, move the rule down the pyramid (see [`references/trust-pyramid.md`](./skills/verify-first/references/trust-pyramid.md)).

## Deep Dives

<details>
<summary><strong>Prompt examples (coding, PR review, research, security vetting)</strong></summary>

```text
exitzero: fix the rounding bug in price_calc.py and prove the CLI rejects negative discounts.
exitzero: review this PR diff and flag bloat, broken callers, and low-value tests.
exitzero: synthesize these meeting transcripts into sourced decisions, actions, and open questions.
exitzero: vet this downloaded skill folder before I install it.
```

</details>

<details>
<summary><strong>Proof Bundle output contract</strong></summary>

Every non-trivial `exitzero` task ends with:

- **Goal:** One sentence describing the change or deliverable.
- **Skills applied:** Which of the six modules ran and which were skipped (with one-line reason).
- **Checks run:** Exact command(s), exit code, and key raw output lines.
- **User-path proof:** Observed live behavior, artifact path, or checked side effects (include `APPROVE`, `CAUTION`, or `REJECT` if security triage ran).
- **Independent review:** Binary gate result from a fresh context (or `not run`).
- **New guardrail:** Check or test added (or `none needed`).
- **Skipped and risks:** Unchecked paths, prerequisites, tentative inferences, open questions, and remaining risk.

</details>

<details>
<summary><strong>What <code>scripts/verify.py</code> enforces (CLI flags and checks)</strong></summary>

CLI flags: `--root <path>`, `--max-desc <int>` (default `200`), `--release` (fails if template placeholders remain unreplaced).

1. **Agent Skills spec:** strict 6-field frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`), folder-to-name match, `<= 200` char description, `<= 500` line body, zero em/en-dashes, valid relative links.
2. **Umbrella trigger contract:** `skills/exitzero/SKILL.md` exists, mentions `exitzero` in its `description`, and backtick-references every sibling folder in `skills/`.
3. **Manifest integrity:** valid JSON, aligned `name` and `version`, required fields, and root containment across `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `.cursor-plugin/plugin.json`.
4. **Static security and hygiene:** rejects invisible/bidi Unicode, piped download-to-shell installers, dynamic `eval`/`exec`, shell-mode subprocess calls, hardcoded credential patterns, SSH key path access, leaked draft citation tags, and Python syntax errors.
5. **Legal and README integrity:** verifies all 10 required governance/legal files exist and that every local `README.md` link, `src`, `srcset`, or `href` asset path stays inside the repo root and exists.

</details>

<details>
<summary><strong>Repository map</strong></summary>

```text
exitzero/
├── assets/                   # Dark/light animated SVGs, demo.gif, social-preview.png
├── skills/
│   ├── exitzero/             # Self-contained umbrella trigger skill
│   ├── verify-first/         # Inverse Trust Pyramid + references/trust-pyramid.md
│   ├── create-verify-harness/
│   ├── minimal-change/
│   ├── test-gate/
│   ├── evidence-synthesis/
│   └── skill-security-gate/
├── scripts/verify.py         # Stdlib-only canonical verification gate
├── tests/test_verify.py      # Golden-path CLI test + 13 negative controls
├── plugin.json               # Agent Plugins v1.1.0 manifest
├── .claude-plugin/           # Claude Code plugin + marketplace manifests
├── .cursor-plugin/           # Cursor / Grok Build manifest
└── .github/workflows/        # CI workflow running verify.py and unittest
```

</details>

## Verify Locally

Requires Python 3.9+ (standard library only):

```bash
python3 scripts/verify.py --release
python3 -m unittest discover -s tests -v
```

Latest captured output in `exitzero` (`v1.1.0`):

```text
PASS (release): 7 skills, 4 manifests, 10 legal/governance files, 0 issues.
Ran 3 tests in 0.792s

OK
```

Optional static security scan with NVIDIA SkillSpector if installed locally:

```bash
skillspector scan . --no-llm --format json
```

## Scope and Boundaries

- **Included:** Markdown skills, cross-client plugin manifests, stdlib Python verifier, unit/negative-control tests, animated README SVGs/GIF/social card, CI workflow, MIT license, and attribution notices.
- **Not included:** Network calls, bundled binaries, silent package installs, or lifecycle hooks.
- **Unverified here:** Live marketplace installation across external clients (Claude Code, Cursor, Codex, Gemini CLI, OpenCode) must be verified after pushing this repo publicly.
- **GitHub Social Preview:** Upload `assets/social-preview.png` (`1280x640`) under **Settings > General > Social preview** so shared links display the card on GitHub, X, Discord, and Slack.

## Credits

- Guidelines: [`CONTRIBUTING.md`](./CONTRIBUTING.md) · [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md) · [`SECURITY.md`](./SECURITY.md) · [`CHANGELOG.md`](./CHANGELOG.md)
- Attribution: [`CREDITS.md`](./CREDITS.md) · [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md) · [`NOTICE`](./NOTICE)
- License: [MIT License](./LICENSE), Copyright (c) 2026 MahiM09.
