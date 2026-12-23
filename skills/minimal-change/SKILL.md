---
name: minimal-change
description: Deliver the smallest complete change and strip boilerplate, speculative abstractions, and generic AI code or prose slop. Use when writing, refactoring, tightening, or reviewing diffs and code.
license: MIT
metadata:
  version: "1.0.0"
  category: code-quality
  attribution: "THIRD_PARTY_NOTICES.md"
---
# Minimal Change

Solve the entire problem with the least new code while keeping real invariants, callers, tests, and repository conventions intact.

## When to Use

- Writing new code, fixing bugs, refactoring, or choosing dependencies.
- Tightening bloated, over-abstracted, or heavily commented AI-generated code.
- Reviewing a pull request or diff for bugs, broken callers, missing tests, and unnecessary complexity.

## Build Order

Before editing, list every caller, export, test, fixture, and config the change must reach. Then pick the first option that completely solves the task:

1. Skip features, options, and configurability nobody asked for (name skipped items in one line).
2. Reuse an existing helper, pattern, or house component in the repository.
3. Use the standard library or platform API directly.
4. Use an already-installed dependency; never add a package for a few lines.
5. Write the minimum readable code that handles edge cases cleanly.

## Cleanup and Review Checklist

- **Correctness first:** Check broken callers, boundary inputs, auth/security guards, data-loss paths, and swallowed errors before cutting lines.
- **Strip narration slop:** Remove comments that restate the next line, single-use wrappers, pass-through factories, unused parameters, and mock fallbacks inside production code.
- **Keep real constraints:** Never strip validation at external trust boundaries, actionable error handling, legal notices, bug-link notes, hardware limits, or concurrency invariants.
- **Leave a check for risky logic:** Any new non-trivial branch, parser, loop, money calculation, or security check needs one focused test or assertion-based self-check.
- **Mark real shortcuts:** If deferring a known limit intentionally, write `shortcut: <limit>, <upgrade trigger>`.

## Output Format

State the concrete change or concise findings (file, line, impact, smallest fix), then close with one or two lines naming what was skipped or not checked and any risk the user must know.
