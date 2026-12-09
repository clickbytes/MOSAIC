# MOSAIC

**Discovering the optimal boundaries of computing.**

Modular Optimization of Systems, Architecture, Interconnect and Compute.

MOSAIC is an independent research laboratory for architectural design-space exploration. It asks where integration, modularity, specialization and runtime configurability pay off, and where they do not. It does not assume that modular, relational or active-memory hardware wins. A monolith is an eligible outcome.

```mermaid
flowchart TD
    Q[Question and falsifier] --> P[Protocol: freeze inputs and comparison]
    P --> M[Model and feasible architecture space]
    M --> E[Experiments and independent controls]
    E --> R[Immutable result and uncertainty]
    R --> V[Review / counterexample]
    V --> D[Decision / Pareto frontier]
    D --> Q
    D --> A[Next architecture or hardware prototype]
```

## Starting point

- [Research charter](CHARTER.md) — problem, dimensions, boundaries, non-goals.
- [Roadmap](ROADMAP.md) — from exact partition model to calibrated architecture studies.
- [Agent handoff](AGENTS.md) — cold-start workflow.
- [Graph Research Protocol](framework/README.md) — experimental reusable research format.
- [Machine-readable research graph](research/graph.json) — questions, claims, experiments, results, decisions and dependencies.
- [First frozen experiment](experiments/E-0001/PROTOCOL.md) — small synthetic exact partition oracle, not real hardware evidence.
- [Source queue and provenance](research/SOURCES.md).

## Run locally

Python 3.10+ standard library, no packages, no hardware required.

```sh
python3 tools/research.py check
python3 tools/research.py next
python3 tools/research.py graph
python3 -m unittest discover -s tests -v
python3 experiments/E-0001/run.py
```

The graph is the canonical research index. The graph CLI emits Mermaid; the next command shows dependency-ready work. Evidence must carry its protocol, raw output, digest and scope. The framework is a new experimental alternative to the existing record-based research-boilerplate, not a replacement forced on other repositories.

## Relationship to other work

NOVA-X is a candidate engine and source of PCA/active-memory concepts; MOSAIC independently evaluates architectures and boundary economics. PHONIX may provide a sensory workload/accelerator candidate; HIS may provide a hardware lifecycle/initialization use case. No hard dependencies, submodule imports or upstream changes yet. See provenance before integrating any external code. No claim to priority, physical implementation, Windows compatibility or hardware speedup.

## Current evidence

M00 and M01 passed the initial CI controls: 2/8 gates (25%) for implementation and bounded acceptance. [E-0001 report](experiments/E-0001/REPORT.md). This is only framework and synthetic partition correctness, not hardware validation. Next M02: source audit and dimensional cost model. All architectural hypotheses remain open.

## Licence

Public domain. Everything written for this project (text, data and code) is dedicated to the public domain under [CC0 1.0](LICENSE): no rights are claimed, and anyone may copy, change and use it for any purpose without asking. Third-party material keeps its own licence; it is listed in [`CREDITS.md`](CREDITS.md) and marked file by file in [`REUSE.toml`](REUSE.toml).

If you think I deserve a contribution, please put my name somewhere in credits list. That should warm my heart <3
