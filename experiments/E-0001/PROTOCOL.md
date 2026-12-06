# E-0001 — Exact partition enumeration smoke test

Frozen 2026-12-06 before implementation and execution. This is a synthetic mathematical control for the research infrastructure, not an architecture benchmark or a claim that modularity is beneficial.

Question: can an exact small-graph reference enumerate all physical partitions and identify nondominated choices without privileging modularity?

Four fixed functional nodes, A/B/C/D, unit size. Undirected communication edges counted once. Each partition has:
- cut_cost = sum of edge weights across groups;
- integration_cost = sum of n*(n-1)/2 for group size n, a deliberately synthetic pair-interaction proxy, not dollars or silicon area;
- module_count reported separately, not optimized in this pilot.

Cases (integer arbitrary units): zero edges; all six edges weight 1; two disjoint edges A-B and C-D weight 10. Exhaust all 15 set partitions of four nodes, canonical order. Compare reference enumeration against independent exhaustive labeled assignments (4^4 assignments, canonicalized). Compute Pareto minimization on cut_cost and integration_cost with strict dominance, preserving ties. Independent expected controls: zero edges: only singleton partition nondominated; uniform edges: cut+integration=6 for every partition, all 15 nondominated; paired edges: exactly two nondominated partitions (all singleton (20,0), AB|CD (0,2)); wait: a single pair (10,1) is also nondominated, so the complete expected paired set is four partitions: singleton, AB only, CD only, AB|CD. Monolith (0,6) dominated. Freeze the complete four-partition expectation, not the preliminary two-point intuition. All 15 unique partitions for each case, all costs exact, no timings, no random input. Reject unknown nodes, self edges, duplicate undirected edges, negative weights and noninteger weights.

Acceptance: exhaustive candidate and independent assignment sets equal; all three analytical Pareto controls pass; invalid-input tests pass; deterministic JSON output reproduces byte-for-byte. Report all candidates and the full frontier, including ties. Any discrepancy fails the experiment, even if a frontier appears plausible. No inference about chiplet yield, energy, latency, manufacturability, optimal real partition or novelty. Next: physical units and measured/source-calibrated cost model, not larger synthetic graphs alone.
