# E-0001 — result

Frozen protocol commit 6de50f2c2df092580890d615d2a395a92a9bf4da; execution commit 042a655a474ffb15b849d19e9296549511310889. [CI run 47708422374](https://github.com/clickbytes/MOSAIC/actions/runs/47708422374), job 146268204693, Python 3.14.4. Command: python3 experiments/E-0001/run.py. The two executions produced byte-identical JSON; SHA-256 is recorded in R-0001. All 15 unit tests passed (12 graph and 3 partition tests).

| Synthetic case | Enumerated partitions | Nondominated partitions |
|---|---:|---:|
| Empty communication | 15 | 1 |
| Uniform communication | 15 | 15 |
| Two strongly coupled pairs | 15 | 4 |

45 candidate evaluations; independent enumeration of 256 labeled assignments canonicalized to 15 partitions. Five invalid edge cases rejected. Additional unit controls enumerate Bell counts for n=0..5. Ties preserved. Uniform case gives cut + integration = 6 for every candidate; paired case has three distinct nondominated cost points, with two distinct partitions tied at (10,1). Monolith is dominated in the paired case. These are consequences of stipulated toy costs, not observations about real computers.

Decision D-0002: M00 and M01 acceptance tests passed in CI (2/8, 25% of initial gates); no independent external replication. No H-0001/H-0002/H-0003 promotion. No empirical, energy, area, yield or performance claims. The graph validator does not enforce historical immutability or scientific truth. Next T-0002 / M02: primary-source audit and dimensional cost model with explicit uncertainty and comparison boundaries.

Raw evidence: [results.json](results.json).
