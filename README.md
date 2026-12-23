# exitzero

A portable, zero-dependency, verification-first AI agent skill suite built for **any LLM or coding agent harness** (Claude Code, Cursor / Grok Build, Codex, Gemini CLI, OpenCode, Copilot CLI, and raw system prompts).

Type **`exitzero`** in any prompt and the agent runs all six bundled skill disciplines proportionally: security/reversibility gating, evidence grounding, minimal-change planning, harness and test gating, live surface verification, fresh review, and a Proof Bundle report.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/Agent_Skills-compatible-green.svg)](https://agentskills.io/specification)
[![Agent Plugins](https://img.shields.io/badge/Agent_Plugins-v1.1.0-green.svg)](https://agent-plugins.org/specification)

## Quick Trigger: Just Say `exitzero`

Include `exitzero` (or `/exitzero` / `$exitzero`, any case) in any prompt:

```text
exitzero: fix the rounding bug in price_calc.py and prove the CLI rejects negative discounts.
exitzero: review this PR diff and flag bloat, broken callers, and low-value tests.
exitzero: synthesize these meeting transcripts into sourced decisions, actions, and open questions.
exitzero: vet this downloaded skill folder before I install it.
```

- **Full pack installed:** `skills/exitzero/SKILL.md` orchestrates all six sibling skills while staying concise and proportionally skipping inapplicable stages.
- **Standalone / raw LLM system prompt:** Copy just [`skills/exitzero/SKILL.md`](./skills/exitzero/SKILL.md) into your system prompt or custom instructions. It is completely self-contained.

## Skills Included

| Skill | Use When |
| :--- | :--- |
| [`exitzero`](./skills/exitzero/SKILL.md) | **Umbrella trigger:** say `exitzero` to run all six skill disciplines end-to-end on any task. |
| [`verify-first`](./skills/verify-first/SKILL.md) | Building, fixing, or proving work with the Inverse Trust Pyramid, fresh review, and Proof Bundles. |
| [`create-verify-harness`](./skills/create-verify-harness/SKILL.md) | Scaffolding one canonical verify command and Launch/Doctor/Drive/Evidence/Cleanup map for a repo. |
| [`minimal-change`](./skills/minimal-change/SKILL.md) | Writing the smallest complete change, removing boilerplate slop, or reviewing PRs/diffs. |
| [`test-gate`](./skills/test-gate/SKILL.md) | Gating new tests or running a read-only `R/F/C/D` audit across an existing suite. |
| [`evidence-synthesis`](./skills/evidence-synthesis/SKILL.md) | Turning transcripts, notes, logs, or docs into source-cited decisions, actions, and risks. |
| [`skill-security-gate`](./skills/skill-security-gate/SKILL.md) | Running two-line security and license triage (`APPROVE`/`CAUTION`/`REJECT`) before installing or publishing skills. |

## Quick Situation Router

| You Want To... | Start With | Next |
| :--- | :--- | :--- |
| Apply the entire workflow automatically | `exitzero` | Follows all six skills proportionally |
| Ship a feature or fix and prove it works | `verify-first` | `minimal-change` (fresh reviewer) |
| Set up local + CI verification in a repo | `create-verify-harness` | `test-gate` |
| Review a bloated or risky PR diff | `minimal-change` | `test-gate` |
| Clean up flaky or redundant tests | `test-gate` | `verify-first` |
| Synthesize videos, PR threads, or meeting notes | `evidence-synthesis` | `verify-first` |
| Vet a downloaded skill or plugin safely | `skill-security-gate` | Install only on `APPROVE` |

## Installation

**Universal (`npx skills` CLI by Vercel):**

```bash
npx skills add M09XD/exitzero
# Or install only the standalone umbrella trigger skill:
npx skills add M09XD/exitzero --skill exitzero
```

**Claude Code Marketplace / Plugin:**

```text
/plugin marketplace add M09XD/exitzero
/plugin install exitzero@exitzero-marketplace
```

**Cursor / Grok Build:**
Open plugins and install from `https://github.com/M09XD/exitzero` (manifest at `.cursor-plugin/plugin.json`).

**Manual Copy (Gemini CLI, Codex, OpenCode, or raw LLM prompts):**
Copy `skills/exitzero/` (or the full `skills/` directory) into your client's skills folder (for example `.agents/skills/`), or paste `skills/exitzero/SKILL.md` directly into your agent's system instructions.

## Verify Locally (Same Gate as CI)

Requires Python 3.9+ (standard library only, zero external packages):

```bash
python3 scripts/verify.py
python3 -m unittest discover -s tests -v
```

`scripts/verify.py` validates:

1. Agent Skills spec frontmatter (strict six-field check, name-to-folder match, `<= 200` character description cap, `<= 500` line body, valid relative links).
2. Umbrella orchestrator contract (`skills/exitzero/SKILL.md` exists, mentions the `exitzero` trigger in its description, and references every sibling skill folder).
3. Manifest integrity and containment across `plugin.json`, `.claude-plugin/`, and `.cursor-plugin/` (no path traversal, aligned name/version).
4. Static skill-security rules (invisible/bidi Unicode, piped download-and-execute shell installers, dynamic code evaluation, shell-mode subprocess calls, hardcoded secret patterns, SSH key access, Python AST syntax check).
5. Presence of required legal/governance files and zero leaked draft citation markers.

## Before You Publish Publicly

1. Confirm owner metadata is set to `MahiM09` (`https://github.com/M09XD/exitzero`) in `README.md`, `LICENSE`, `NOTICE`, `plugin.json`, `.claude-plugin/`, and `.cursor-plugin/`.
2. Run `python3 scripts/verify.py --release` and confirm exit `0`.
3. Optionally scan with NVIDIA SkillSpector before publishing:
   ```bash
   skillspector scan . --no-llm --format json
   ```
4. Initialize git, push to `https://github.com/M09XD/exitzero`, and mark the `verify` GitHub Action as a required branch-protection check.

## Credits and License

Released under the [MIT License](./LICENSE). This repository is an original clean-room synthesis; full copyright notices, Apache-2.0 references, upstream links, and trademark disclaimers are in [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md) and [`CREDITS.md`](./CREDITS.md).
