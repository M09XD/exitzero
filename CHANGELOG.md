# Changelog

## 1.1.0 - 2026-12-23

- Renamed suite and manifests from `verified-agent-skills` to `exitzero` (aligned across `plugin.json`, `.claude-plugin/`, `.cursor-plugin/`, `NOTICE`, `AGENTS.md`, and `README.md`).
- Added self-contained umbrella orchestrator skill `skills/exitzero/SKILL.md` triggered whenever `exitzero` (any case, `/exitzero`, or `$exitzero`) appears in a prompt, executing all six skill disciplines end-to-end with a unified Proof Bundle output contract.
- Added orchestrator consistency checks in `scripts/verify.py` and two targeted negative controls in `tests/test_verify.py` ensuring `skills/exitzero/SKILL.md` always keeps the `exitzero` trigger keyword and references every sibling skill.

## 1.0.0 - 2026-12-23

- Initial public release with six clean-room skills: `verify-first`, `create-verify-harness`, `minimal-change`, `test-gate`, `evidence-synthesis`, and `skill-security-gate`.
- Added Agent Plugins v1.1.0 (`plugin.json`), Claude Code (`.claude-plugin/`), and Cursor / Grok Build (`.cursor-plugin/`) manifests pointing to `./skills`.
- Added stdlib-only `scripts/verify.py` gate, `tests/test_verify.py`, and `.github/workflows/verify.yml`.
- Added full MIT license template, `NOTICE`, `THIRD_PARTY_NOTICES.md`, `CREDITS.md`, `SECURITY.md`, `CONTRIBUTING.md`, and `CODE_OF_CONDUCT.md`.
