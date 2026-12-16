---
name: formal-spec
description: "Design and verify a formal spec for protocols, concurrent interleavings, crash consistency between durable writes, or invariants using Quint, TLA+, or Promela/Spin. Skip simple scripts, UI, config, data-parallel loops, and functions one unit test decides."
---

# Formal spec

## 1. Gate (Stop if overkill)

Do not write a formal spec when a unit test, property test, or the language's race detector decides the issue (config, UI, one-off scripts, single-input logic, disjoint parallel loops, mutex-guarded memory order).

Proceed only when correctness depends on **multi-step interleavings, crash recovery between non-atomic writes, message loss/reordering, or strict state invariants**.

## 2. Anti-cheat & architecture rules (Critical)

- **Never bend real code just to please a prover.** If modeling forces unnatural changes to product architecture, stop and ask the owner rather than warping the design.
- **Never weaken the spec to get a green run.** Do not relax invariants, add unrealistic assumptions, or merge two separate I/O/crash points into one atomic step.
- **Keep 1:1 traceability.** Before writing syntax, state in two lines what holds and what breaks for the user if it fails, and map every spec state/step to the exact target files or functions.
- **Clarify first.** Treat the spec as a design step before changing product code — do not edit product code unless asked.

## 3. Pick one checker (Do not run two for the same property)

| What you are verifying | Language | Commands |
| --- | --- | --- |
| State machine, protocol, crash between durable writes | **Quint** (default) | `quint typecheck`, `quint run`, `quint verify` |
| Quint cannot express it, TLAPS needed, or repo uses `.tla` | **TLA+** (or PlusCal) | TLC (`tla2tools.jar`) or Apalache |
| Processes & channels: loss, reordering, deadlock, LTL | **Promela** | `spin` (requires `gcc` to compile `pan.c`) |

*(Only if the task strictly requires an unbounded math theorem or proved function contracts: use Lean, Dafny, or Rust Kani.)*

**Installing a missing checker:**
- You may install lightweight dev checkers (`@informalsystems/quint` via npm, or `tla2tools.jar` using existing JDK) as dev tools outside the product runtime.
- If **Spin** lacks `spin` or a C compiler (`gcc`), or an uncommon tool needs a heavy SDK (Lean/Rust/MinGW), do not install heavy toolchains silently — ask the owner, or fall back to Quint/TLA+.

## 4. Bound & red-check before keeping

1. **State the finite bound** (number of actors, messages, crashes, or steps) and explicitly list what the bounded run does **not** cover.
2. **Prove the invariant has teeth (Negative test):** temporarily break one guard or reorder a step, confirm the checker catches the violation, restore it, and confirm the pass returns.
3. Save specs under `spec/` (or beside the module) with a short rerun note (exact command + target commit/files). Never commit checker build outputs (`pan.*`, `.tmp`, logs).