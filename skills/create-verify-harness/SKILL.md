---
name: create-verify-harness
description: Design and scaffold a project-local verification harness with one canonical verify command and a launch, doctor, drive, evidence, and cleanup workflow. Use when adding verification to a repo.
license: MIT
metadata:
  version: "1.0.0"
  category: verification
  attribution: "THIRD_PARTY_NOTICES.md"
---
# Create Verify Harness

Build a reusable, project-local verification workflow so any agent or human can run one command to prove changes work on the real surface.

## When to Use

- Onboarding a repository to verification-first agent workflows.
- Replacing ad-hoc manual checks with a single repeatable local and CI gate.
- Setting up isolated browser, CLI, API, or document proof recipes before parallelizing agent work.

## Workflow

1. **Inspect existing tooling:** Read manifests (`package.json`, `pyproject.toml`, `Makefile`, `Cargo.toml`, CI configs). Reuse existing test, lint, and typecheck commands instead of adding duplicate runners.
2. **Create one canonical verify command:** Chain fast checks first so failures exit early:
   - Schema, manifest, and syntax checks
   - Typechecks and lint / boundary rules
   - Unit and integration tests at real boundaries
   - Build / packaging check
   Wire local runs and CI to invoke the exact same command (for example `make verify`, `npm run verify`, or `python3 scripts/verify.py`).
3. **Write a project-local verification map** covering five explicit sections:
   - **Launch:** How to start the app, server, or CLI in an isolated temp directory or port.
   - **Doctor:** Read-only health check proving dependencies and startup are healthy before driving flows.
   - **Drive:** Exact real-user journeys to exercise (ARIA roles/URLs for UI, CLI args/exit codes for binaries, HTTP requests for APIs).
   - **Evidence:** What raw outputs, logs, screenshots, or diffs prove pass/fail without guessing.
   - **Cleanup:** How to tear down only the processes and temp paths started by this run.
4. **Add a clean `AGENTS.md` pointer:** Reference the canonical verify command and verification map in one short line so agents reliably discover it without stuffing long tutorials into context.
5. **Prove the harness itself:** Run the verify command once on clean state (expect exit 0) and once against a deliberate negative control (expect non-zero with a clear fix message), then revert the negative control.

## Gotchas

- Do not assume a single static command covers live UI or concurrency bugs; pair fast CI gates with explicit runtime smoke steps.
- Never kill processes by broad name matching during cleanup; track exact PIDs or temp directories.
- Keep verification scripts dependency-free where possible so contributors and CI run them identically.
