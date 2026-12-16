---
name: algorithm-steering
description: "Stop naive algorithms and over-heavy runtime designs before and after coding. Use when writing tick/event handlers, loops over entities/chunks/collections, caches, search, or adding external servers, models, or heavy dependencies."
---

# Algorithm steering

Passing tests only prove correctness, never acceptable cost. Naive O(N²)/full-scan code and over-heavy runtime dependencies usually pass small unit tests.

## 1. Before the first line of code

In 2–3 lines, state the operational scale before writing the implementation:
- **Call rate & scale:** how often this runs (per tick, per request, once) and max expected N (entities, blocks, rows, files).
- **Chosen structure / bound:** what index, cache, subscription, or batching keeps one call within a small finite bound.
- **Dependency check:** can this use plain data structures, templates, or existing tools instead of spawning an external service, network call, or heavy model?

## 2. After the first working draft ("Wait — is this naive?")

Before finishing, re-read your own draft as a skeptic and check these four red flags:
1. **Full scan instead of an index:** iterating all entities, chunks, files, or records for one owner, key, or event.
2. **Repeated work inside a loop:** N+1 queries, re-parsing, allocations, or I/O inside a hot loop.
3. **Cannon for a sparrow:** pulling a heavy runtime, background server, local LLM, or network dependency for a task solvable with a table, state, or simple heuristic — ask the owner before adding heavy runtime weight.
4. **Accidental quadratic scaling:** nested scans or repeated linear lookups where a map/set fits.

If any red flag hits: **stop, delete the naive draft, and rewrite with the right data structure.** Do not bolt patches onto a naive loop.