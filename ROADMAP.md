# MOSAIC research roadmap (initial)

Fixed eight gates for the first research cycle. Count implementation and acceptance separately; infrastructure smoke tests do not establish physical validation. Do not expand denominator to inflate or conceal results.

| Gate | Exit criterion |
|---|---|
| M00 | Graph research framework, validation, next-task query, reproducible smoke tests, negative tests. |
| M01 | Exact small partition reference, frozen protocol, independent enumeration, correct Pareto frontier and raw evidence. |
| M02 | Source audit and dimensional cost model: traffic, bandwidth, latency, area/yield/package/assembly, lifecycle; calibrated ranges or explicit unknowns. |
| M03 | Design-space generator and constraints; monolith/chiplet/board/active-memory options; exact oracle vs scalable heuristic on held-out graphs. |
| M04 | Workload traces and communication model: contention, scheduling and synchronization; matched conventional baselines, synthetic vs measured traces distinguished. |
| M05 | Pareto and sensitivity analysis; multiple objectives and uncertainty; robust and dominated regions; compare static and adaptive choices. |
| M06 | Selected subsystem prototype (e.g. active memory or interconnect) with reference/RTL or calibrated simulator; quantify error and costs. |
| M07 | Independent reproduction, cross-workload decision atlas, integration/replication handoff and explicit no-go cases. |

Start with M00/M01. M02 is prerequisite for meaningful chiplet economics. M03/M04 can proceed in parallel only after scope and contracts are frozen. M05 needs both. Do not treat the toy integration-cost proxy as actual silicon area or production cost. Actual full-system simulation, Linux boot and OS compatibility are optional later tracks, not gate inflation.

## First decision questions
- Where does crossing an interface dominate benefits of independent modules?
- When does yield/reuse/repair savings outweigh packaging and communication overhead?
- When is logical modularity with physical integration superior?
- When is active RAM microcode worthwhile, and at which block/bank granularity?
- Which properties should be fixed in silicon versus configurable at boot or runtime?
