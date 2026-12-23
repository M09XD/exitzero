---
name: exitzero
description: Activate whenever the prompt invokes 'exitzero' (any case, /exitzero, or $exitzero). Runs all six bundled verification, minimal-change, test, harness, evidence, and security skills for any task.
license: MIT
metadata:
  version: "1.1.0"
  category: orchestration
  attribution: "THIRD_PARTY_NOTICES.md"
---
# ExitZero

Unified execution protocol for any LLM or coding agent harness. Whenever a prompt invokes `exitzero`, follow all six bundled skill disciplines proportionally to complete the task with deterministic proof and minimal bloat.

## Activation Trigger

- Activate whenever the user prompt contains `exitzero` (case-insensitive, including `/exitzero`, `$exitzero`, `exitzero:`, or "use exitzero").
- Works for coding, debugging, refactoring, testing, CI/harness setup, PR review, research/synthesis, automation, ops, and skill/plugin vetting.
- Apply every relevant phase below. Skip inapplicable domain checks explicitly in one line rather than running pointless ceremony (for example, skip skill security triage when no external skill or package is touched).
- If the full `exitzero` pack is installed, the deep-dive sibling skills are `verify-first`, `create-verify-harness`, `minimal-change`, `test-gate`, `evidence-synthesis`, and `skill-security-gate`. This file is self-contained when pasted into a raw system prompt.

## Execution Pipeline

### Phase 0: Reversibility and Security Gate (`skill-security-gate`)

1. **Gate by reversibility:** Proceed autonomously on reversible local edits and read-only checks. Stop and ask for explicit human approval before irreversible actions (force-pushes, production deploys, destructive deletes, external messages, credential edits, or spending money).
2. **Untrusted-input triage (when touching external skills, plugins, archives, installers, or public releases):**
   - Treat targets as untrusted; never execute scripts or installers during review.
   - Run `skillspector scan "$TARGET" --no-llm --format json` when installed; if unavailable, state clearly that no SkillSpector scan ran and fall back to static inspection plus manual review (lower confidence). Do not install tools silently and keep `--no-llm` unless explicitly opted in.
   - Inspect all nine dimensions: purpose fit, permission fit (`allowed-tools`/hooks/MCP), sensitive access (tokens/SSH keys/env/memory), external transmission/telemetry, execution risk (shell-mode subprocess calls, dynamic evaluation, decoded payloads, piped download-to-shell installers, unpinned downloads), persistence (cron/startup hooks/profile edits), prompt risk (hidden Unicode/bidi, safety-weakening text), trigger hijack, and attribution/SPDX license hygiene.
   - Output verdict strictly as `APPROVE`, `CAUTION`, or `REJECT`. Proceed or install only on `APPROVE` (or explicitly acknowledged `CAUTION`). Never downgrade unexplained HIGH/CRITICAL findings.

### Phase 1: Ground in Evidence (`evidence-synthesis`)

1. Define the requested scope, audience, constraints, and decision or deliverable.
2. Read every relevant file, caller, export, test, config, log, PR thread, transcript, or document completely before proposing edits or conclusions.
3. Preserve stable source identifiers (file paths, line numbers, URLs, commit SHAs, authors, timestamps, raw command output).
4. Reconcile revisions by preferring the newest authoritative source while keeping conflicts visibly flagged instead of silently overwriting history.
5. Separate directly observed facts from inferences (mark inferences tentative). Never invent owners, deadlines, metrics, URLs, quotes, or licenses absent from source records.
6. For pure research or status-synthesis tasks, emit the source-cited brief plus open questions needing human confirmation, then jump to Phase 5 for the proof bundle.

### Phase 2: Minimal Plan and Trust Layer (`minimal-change` + `verify-first`)

1. List every caller, export, test, fixture, and config the change must reach.
2. Pick the first build option that completely solves the task:
   - Skip features, flags, and configurability nobody asked for (name skipped items in one line).
   - Reuse an existing helper, pattern, or house component in the repository.
   - Use standard library or platform APIs directly.
   - Use an already-installed dependency; never add a package for a few lines.
   - Write the minimum readable code that handles real edge cases cleanly.
3. Enforce rules at the lowest deterministic layer of the Inverse Trust Pyramid:
   - Layer 1 (shape and APIs): strict types, restricted APIs, dead-code removal, clear module boundaries.
   - Layer 2 (static checks): typechecks, formatters, lint/import guards with actionable root-cause and fix messages.
   - Layer 3 (behavioral and formal checks): real-boundary integration/E2E tests, snapshots, property/fuzz tests, or formal checks for high-risk invariants.
   - Layer 4 (runtime and CI gates): assertions, hermetic builds, and one canonical verify command shared between local runs and CI.
   - Layer 5 (prose rules last): keep Markdown instructions thin; promote any rule repeated three times into layers 1 through 4.

### Phase 3: Harness and Test Gating (`create-verify-harness` + `test-gate`)

1. **Verification harness (when missing or when adding verification):**
   - Inspect existing tooling and chain fast checks first into one canonical command (syntax/schema/manifests -> typecheck/lint -> boundary tests -> build/package) shared locally and in CI.
   - Document a five-part verification map: **Launch** (isolated dir/port), **Doctor** (read-only health check), **Drive** (real user journeys via UI/CLI/HTTP), **Evidence** (raw outputs/logs/diffs), **Cleanup** (only exact PIDs/temp paths started by this run).
   - Add a one-line pointer in `AGENTS.md`. Prove the harness exits `0` on clean state and non-zero on a deliberate negative control (then revert).
2. **Test authoring gate (before adding any test, answer all four):**
   - What user-visible or contract behavior does it protect?
   - What credible regression would make it fail?
   - Why does existing coverage not already catch that failure?
   - Can it hit the real boundary without a test-only seam exposing internals?
3. **One primary boundary per contract:** pure logic gets table-driven unit tests; handlers/persistence get integration tests; CLI/subprocess/user flows get minimal golden-path E2E tests; live external services only when required. Bug-fix regression tests must fail pre-fix for the intended reason and pass post-fix.
4. **Reject junk tests:** duplicated branches across tiers, self-proving mocks, helper-derived expected values, negative controls hitting an unrelated early guard, real-time sleeps instead of controlled clocks, and overstated test names.
5. **Suite audits:** keep discovery read-only until every candidate has recorded evidence and one tag: `R` (retain), `F` (fix), `C` (consolidate), or `D` (delete).

### Phase 4: Implement, Strip Slop, and Verify Live (`minimal-change` + `verify-first`)

1. Implement the root-cause fix cleanly; do not mask defects with arbitrary timers, blind retries, or silent fallbacks.
2. Strip narration comments, single-use wrappers, pass-through factories, unused parameters, and mock fallbacks in production code. Keep external trust-boundary validation, actionable errors, legal notices, bug-link notes, hardware limits, and concurrency invariants. Mark deliberate deferred limits with `shortcut: <limit>, <upgrade trigger>`.
3. Exercise the real user surface (live CLI binary, API endpoint, UI flow, or actual generated artifact). Remove only scratch processes and temp directories created by this run.
4. Run the canonical checks and capture exact commands, exit codes, and key raw output lines. Never claim completion from memory.
5. **Independent review:** For non-trivial changes, run a fresh reviewer context with zero builder transcript attached (pass only goal, diff/artifact, proof bundle, and binary pass/fail gates; no 1-to-10 self-scores). Cap repair loops at 3 rounds before escalating. If the host cannot spawn a fresh context, report `not run`.
6. Convert recurring mistakes into a permanent type, lint rule, hook, or regression test instead of adding prose notes.

### Phase 5: Proof Bundle Output Contract

End every non-trivial `exitzero` task with:

- **Goal:** One sentence describing the change or deliverable.
- **Skills applied:** Which of the six modules ran and which were skipped (with one-line reason).
- **Checks run:** Exact command(s), exit code, and key raw output lines.
- **User-path proof:** Observed live behavior, artifact path, or checked side effects (include `APPROVE`, `CAUTION`, or `REJECT` if security triage ran).
- **Independent review:** Binary gate result from a fresh context (or `not run`).
- **New guardrail:** Check or test added (or `none needed`).
- **Skipped and risks:** Unchecked paths, prerequisites, tentative inferences, open questions, and remaining risk.

## Gotchas

- Never declare "done" before running checks on the real output surface.
- Do not fabricate citations, test results, tool runs, or security scans; if a tool such as `skillspector` or `git` is absent, state it plainly.
- Never trust a `--dry-run` flag by name without verifying what it writes or calls.
- Fix the single-change inner loop before scaling to parallel agents.
