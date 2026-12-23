# The Inverse Trust Pyramid

Use this reference when deciding whether a recurring mistake belongs in a type signature, a lint rule, a test, or a Markdown file.

| Layer | Enforcement | Typical Examples | Agent Reliability |
| :--- | :--- | :--- | :--- |
| 1. Shape and APIs | Deterministic | Directory-level module boundaries, banned error-prone APIs, strict types, deleting dead code | Highest: impossible to violate |
| 2. Static analysis | Deterministic | Typecheckers, custom lint rules with fix instructions, import-graph guards, secret/injection scans | Very high: fails in seconds |
| 3. Testing | Deterministic | Integration/E2E at real boundaries, snapshots, property-based/fuzz tests, differential tests | High: catches behavioral drift |
| 4. Formal methods | Deterministic | TLA+ model checking, Lean proofs, Z3 solvers for concurrency/ordering/math invariants | High: proves edge-case properties |
| 5. Runtime checks | Deterministic | Assertions, invariants, deterministic simulation, record/replay, canary flags | High: catches live anomalies |
| 6. Feedback loop | Deterministic | Single canonical verify command, hermetic builds, sandboxed execution, CI gates | High: blocks bad merges |
| 7. Prose and prompts | Probabilistic | `AGENTS.md`, `SKILL.md`, review checklists backed by small eval sets | Lowest: keep thin and last |

## Promotion Rule

When an agent repeats the same mistake in review:

1. Check if layer 1 can remove the API or state entirely.
2. Otherwise check if layer 2 can fail fast with an instructive error pointing to the exact fix.
3. Otherwise add a focused test at the real boundary (layer 3) or an invariant/verify script step (layers 4-6).
4. Add prose (layer 7) only when no deterministic check can express the rule, and attach at least one eval case.
