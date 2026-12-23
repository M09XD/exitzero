# Security Policy

AI agent skills run with the permissions of the host agent. Always inspect skills, plugin manifests, and scripts before installing or enabling them.

## Reporting a Vulnerability

If you discover prompt injection, unsafe command patterns, path traversal, leaked credentials, or broken licensing in this repository, please open a private security advisory on GitHub (or email the repository maintainer listed in your fork settings) before opening a public issue.

## Built-In Security Hygiene

- Run `python3 scripts/verify.py` before installing or merging changes.
- Before installing this or any third-party skill repo, run NVIDIA SkillSpector if installed:
  ```bash
  skillspector scan . --no-llm --format json
  ```
- None of the skills in this repository make network calls, bundle binaries, install packages silently, or register lifecycle hooks.
