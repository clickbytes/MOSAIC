# Research charter

## Primary question
Given workloads, resource limits and a hardware technology envelope, which partition of computational functions into physical and logical modules gives the best feasible tradeoffs? Is joint algorithm/placement/configuration selection useful beyond existing design-space exploration? Define a candidate as a typed graph of functionality, resource demands and communication, plus a partition, placement, implementation choices and runtime policy. Keep physical and logical graphs distinct; multiple logical modules may share one die, and one logical service can span dies.

## Independent axes
Logical (interfaces), physical (die/package/board boundaries), functional (role specialization or reconfiguration), production (independent fabrication/test/yield), service (replaceability/upgradeability) and runtime (remapping and power domains). Separate physical P parameters fixed at synthesis/fabrication from C boot/config and D runtime choices supported by P. No runtime creation of transistors or arbitrary conversion of RAM to ALUs. A modular logical API need not incur off-chip traffic.

## Model
Nodes describe state, compute, protection, thermal/power/area demands and implementation options. Edges or hyperedges describe directed traffic volume/rate, bursts, latency deadlines, coherence, ordering and dependencies. A partition assigns nodes to domains with explicit interfaces and admissible technology. Edge cut is a proxy only: actual costs require placement, routing, serialization, contention, protocol, memory traffic, queueing and synchronization. Include physical floorplan, process and package constraints, manufacturing yield, test/assembly, BOM, replacement/repair, workload horizon, failure and lifecycle. Do not mix units in an objective without declared weights and normalization. Prefer Pareto fronts with hard correctness, isolation, performance and budget constraints; report uncertainty, sensitivity and dominated regimes.

Candidate boundaries span gates/registers/ALU/L1/L2/L3/cores/vector units/accelerators, memory subarray/bank/active microcode engines, NoC, storage and I/O/network, board and cluster. Compare monolith, chiplets, heterogeneous SoC, replaceable modules, host + accelerator, fixed PIM, adaptive logical active blocks. Coarse and fine granularity extremes may be optimal. Physical granularity and logical active block size independent. Shared microcode with program IDs can avoid per-cell execution hardware; charge metadata, queues, ECC, guards, migration and power/thermal costs.

Workloads: dense GEMM/streaming, sparse/dynamic graphs, local and global events, stencil/heat, particle workloads, database scans, random access, sensory pipelines, mixed desktop/I/O, idle and upgrades. Include negative controls (global invalidation, saturated interconnect, tightly coupled ALU/register hot path, small systems and no reuse). Match algorithms, precision, outputs, physical budgets and functionality; separate algorithmic from hardware improvement. Strong conventional baseline and existing autotuning/partitioning approaches required.

## Hypotheses (unconfirmed)
H-0001: boundary economics is workload and technology dependent; integration/modularity extremes are not universally dominant. H-0002: separating logical from physical granularity may improve feasible frontiers. H-0003: joint placement/representation selection may outperform independent choices after search and migration costs. None implies a new physics law, universal CPU, breakthrough or finished chip.

## Project division
MOSAIC owns neutral boundary optimization and architecture comparisons. NOVA-X owns REL execution, reduction correctness, active-memory microcode semantics and RESOLVE prototypes. PHONIX owns sensory specialization; HIS owns lifecycle/initialization protocols. External projects are candidate inputs only. Preserve their autonomy. No compulsory NOVA-X dependency; use pinned trace/manifest adapters if a candidate becomes available. Do not transfer a research claim without provenance.

## Non-goals
No fabrication, production OS, native Windows port, arbitrary physically impossible machine, or promise of performance. The nearest project is an auditable partition/design-space lab, not a full simulator. Theoretical cost proxies, simulation, synthesis estimates and measured hardware are separate evidence classes. Report what does not work.
