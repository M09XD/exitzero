# Agent Instructions

This repository publishes the unified `exitzero` orchestrator skill and six focused sub-skills under `skills/<name>/SKILL.md`.

Whenever a prompt invokes `exitzero`, load `skills/exitzero/SKILL.md` so all six skill disciplines (`verify-first`, `create-verify-harness`, `minimal-change`, `test-gate`, `evidence-synthesis`, and `skill-security-gate`) run proportionally.

## Canonical Gate

Run both commands after any edit and include their exit codes and raw output lines:

```bash
python3 scripts/verify.py
python3 -m unittest discover -s tests -v
```

For tagged public releases, also run `python3 scripts/verify.py --release` and fix any remaining template placeholders.

## Repository Map

- `skills/`: Single source of truth for `exitzero` and its six sibling sub-skills (Agent Skills open format).
- `plugin.json`: Portable Agent Plugins v1.1.0 manifest.
- `.claude-plugin/` and `.cursor-plugin/`: Client-specific manifests pointing to `./skills`.
- `scripts/verify.py`: Stdlib-only verification gate (spec, orchestrator coverage, manifests, security, legal files).
- `tests/test_verify.py`: Golden-path CLI test plus table-driven negative controls.
- `THIRD_PARTY_NOTICES.md` and `CREDITS.md`: Required attribution notices.

## Rules

- Keep `SKILL.md` frontmatter restricted to the six standard Agent Skills spec fields.
- Keep `skills/exitzero/SKILL.md` self-contained and referencing every sibling skill directory in `skills/`.
- Never copy third-party `SKILL.md` text verbatim without adding its full notice to `THIRD_PARTY_NOTICES.md`.
- Encode repeated corrections inside `scripts/verify.py` and `tests/test_verify.py` instead of expanding prose notes.
