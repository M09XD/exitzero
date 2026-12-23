---
name: test-gate
description: Gate new tests and audit existing suites for value, duplicate coverage, mocks that prove themselves, and missing regressions. Use when writing, editing, reviewing, or auditing tests.
license: MIT
metadata:
  version: "1.0.0"
  category: testing
  attribution: "THIRD_PARTY_NOTICES.md"
---
# Test Gate

Keep test suites fast, sharp, and anchored to real user-visible contracts instead of inflating coverage counts with low-value or duplicated assertions.

## When to Use

- Adding or changing tests during feature work or bug fixes.
- Reviewing test additions in pull requests.
- Auditing an existing test suite to remove flaky, redundant, or implementation-coupled tests.

## Authoring Gate

Before writing any new test, answer all four questions. If any answer is missing, do not add it yet:

1. What user-visible or contract behavior does it protect?
2. What credible regression would make it fail?
3. Why does existing coverage not already catch that failure?
4. Does it require a test-only seam exposing internals? If yes, move the test to the real boundary (an injected clock or config already read in production is fine).

## Boundary Rule

Give each contract one primary test at the strongest boundary that can reach it:

- Pure logic: unit test (prefer table-driven rows over near-duplicate functions).
- Handlers, adapters, persistence: integration test.
- CLI, subprocess, or user flow: a small set of golden-path E2E tests.
- Live external services: only when the contract requires the real platform.

A bug-fix regression test must fail on the pre-fix code for the intended reason, then pass after the fix.

## Reject These Junk Patterns

- Replaying the exact same branch identically across unit, integration, and E2E tiers.
- Mocks or stubs that reimplement the behavior under test.
- Expected values computed by the helper being tested instead of an independent source.
- Negative controls that pass for an unrelated early guard.
- Real-time sleeps on retry timers or production timeouts instead of a controlled clock.
- Test names claiming broader coverage than the assertions exercise.

## Audit Mode Ledger

Keep discovery read-only until every candidate has recorded evidence (what it detects, what stronger proof remains, and any test-only seam freed). Classify each candidate with one line:

- `R` retain: names the contract and regression it protects.
- `F` fix: keep the contract, repair a weak assertion.
- `C` consolidate: names the sibling table row or stronger suite absorbing it.
- `D` delete: names the remaining proof or confirms no contract exists.
