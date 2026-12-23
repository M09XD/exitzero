---
name: verify-first
description: Enforce verification-first workflows for any LLM or agent using deterministic checks, real-user testing, fresh review, and proof bundles. Use when building, fixing, or verifying work.
license: MIT
metadata:
  version: "1.0.0"
  category: verification
  attribution: "THIRD_PARTY_NOTICES.md"
---
# Verify First

Prove work with deterministic checks and real-surface evidence instead of confident prose summaries. Works on any LLM or agent harness across coding, automation, ops, and research.

## When to Use

- Implementing, refactoring, or debugging software with an AI agent.
- Reviewing an agent-produced diff, pull request, script, or deliverable.
- Converting repeated agent mistakes into permanent automated checks.
- Running high-stakes non-coding workflows where silent errors are costly.
- Skip heavy multi-stage loops for trivial typo edits or isolated lookups.

## Core Priority Order

Read `references/trust-pyramid.md` when choosing where to enforce a rule. Invest in the lowest deterministic layer first:

1. **Shape and APIs:** Delete dead code, restrict error-prone APIs, split boundaries by directory or module, and make illegal states unrepresentable with types.
2. **Static checks:** Typechecks, formatters, import-boundary guards, and instructive lint errors that explain both the root cause and the exact fix.
3. **Behavioral and formal checks:** Real-interface integration/E2E tests, snapshots, property-based or fuzz tests, and formal models (TLA+, Lean, Z3) for high-risk concurrency or algorithms.
4. **Runtime and CI gates:** Assertions, invariants, hermetic builds, and one canonical verify command shared between local runs and CI.
5. **Prose rules (last):** Keep Markdown guidance thin. Any rule repeated three times in prose should be promoted into layers 1 through 4.

## Execution Rules

1. **Done means proven:** Never declare completion from memory or "tests pass." Run the check and report the exact command, exit status, and relevant raw output.
2. **Test like a real user:** Exercise the live UI, CLI binary, API endpoint, or real output artifact instead of internal setters or mocks of the core boundary. Clean up scratch processes and temp files you created.
3. **Separate builder from reviewer:** For non-trivial changes, run a fresh reviewer context with zero builder transcript attached. Give it only the goal, diff/artifact, proof bundle, and binary pass/fail gates (no 1-to-10 self-scores). Cap repair loops at 3 rounds before escalating.
4. **Gate by reversibility:** Proceed on reversible local or read-only checks. Require explicit human approval before irreversible actions (force-pushes, production deploys, destructive deletes, external messages, credential edits, spending money).
5. **Promote corrections into checks:** Fix root causes instead of adding timers, retries, or silent fallbacks. Remove workaround-justifying comments that invite agents to copy hacks. Encode the lesson as a type, lint rule, hook, or test.

## Proof Bundle Format

End non-trivial tasks with:

- **Goal:** One sentence describing the change.
- **Checks run:** Exact command(s), exit code, and key raw output lines.
- **User-path proof:** Observed live behavior, artifact path, or checked side effects.
- **Independent review:** Binary gate result from a fresh context (or `not run`).
- **New guardrail:** Check or test added (or `none needed`).
- **Skipped and risks:** Unchecked paths, prerequisites, and remaining risk.

## Gotchas

- Comments and Markdown notes act as escape hatches where agents justify skipping root-cause fixes; keep comments only for non-obvious invariants, legal notices, bug links, or hardware limits.
- Never trust a `--dry-run` flag by name; inspect whether it writes files, touches refs, or makes network calls.
- Fix the single-change inner loop before running parallel agents; scaling an unverified loop multiplies defects and token spend.
