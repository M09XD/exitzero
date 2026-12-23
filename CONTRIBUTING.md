# Contributing

Thank you for contributing. Keep every skill tight, portable, originally written, and deterministically verified.

## Requirements for Every Pull Request

1. **Follow the Agent Skills Spec:** Each skill lives at `skills/<kebab-name>/SKILL.md`, uses only the six standard frontmatter fields (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`), keeps `description` at or under 200 characters for strict client portability, and keeps the Markdown body under 500 lines.
2. **Clean-room & Attribution Rule:** Do not paste third-party `SKILL.md` files or source code without explicit license compatibility, copyright header preservation, and an entry in `THIRD_PARTY_NOTICES.md` and `CREDITS.md`.
3. **Run the Canonical Gate:**
   ```bash
   python3 scripts/verify.py
   python3 -m unittest discover -s tests -v
   ```
   Both must exit `0` locally and in CI.
4. **Promote recurring mistakes into checks:** If review catches the same structural or security mistake repeatedly, add a check to `scripts/verify.py` and a negative control row to `tests/test_verify.py` instead of writing another prose warning.
