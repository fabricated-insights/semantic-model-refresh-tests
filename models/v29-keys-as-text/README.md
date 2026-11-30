# v29-keys-as-text

The baseline with the key columns loaded as text. The most common real-world type mistake: IDs that arrive as text from a source system and stay that way.

## What changed vs baseline

| Table | Columns now text instead of whole number |
|---|---|
| Sales | Order Number, CustomerKey, StoreKey, ProductKey |
| Customer | CustomerKey |
| Product | ProductKey |
| Store | StoreKey |

Everything else, including measures and relationships (now text to text), is the same as in the baseline.

## Why this run

Keys are the highest-cardinality columns in the model: Order Number has 980,666 values on 1M, CustomerKey 104,990. As text they need a hash dictionary instead of value encoding.

## Expected effect

- Model size: larger, mostly in the Sales key columns and their dictionaries.
- Refresh and queries: small differences, if any. No numbers until measured.

## Runs

1. Refresh on F64 with 1M, model sizes.
2. Query workload on F64 with 1M, pages p01 to p20.

## Results

F64, 1M, 2026-11-11 and 2026-11-12. Refresh run `20261112T081715Z-v29-b0f1`, query run `20261112T092209Z-v29-a76d` (all 792 queries succeeded). Query numbers are medians over 5 repeats, cold cache, all visuals of the page at once. The v00 column is the range over its six refreshes and three query runs on F64 with 1M.

| | v00-baseline | v29-keys-as-text |
|---|---|---|
| Refresh peak | 543 to 698 MB | 1,489 MB |
| Power Query peak | 270 to 599 MB | 1,465 MB |
| Duration | 0.6 to 0.8 min | 0.5 min |
| CPU | 55 to 71 s | 56 s |
| Model, backup size in the refresh log | 72.7 MB | 69.0 MB |
| Model in memory right after the refresh | 92.7 MB | 141.9 MB |
| p05 cold, slowest visual | 125 to 141 ms | 141 ms |
| p05 cold, CPU | 313 to 328 ms | 297 ms |
| p20 cold, slowest visual | 672 to 719 ms | 594 ms |
| p20 cold, CPU | 1,890 to 2,172 ms | 1,737 ms |
| p20 cold, peak per query | 58 MB | 28 MB |

- Model: 1.5 times the baseline in memory (141.9 MB against 92.7 MB). The backup size in the refresh log is slightly smaller, as in v28.
- Refresh: the first run peaked at 1,489 MB, almost all Power Query (1,465 MB). Two more runs, alternating with v00-baseline on 2026-11-13, are below. Duration is the same as the baseline.
- Queries: no slower than the baseline, if anything slightly faster on p20. The peak per query halves (28 MB against 58 MB), as in v28. One run.

### Repeat, alternating with v00-baseline, F64, 1M, 2026-11-13

| Run | Harness run | Peak | Power Query | CPU | In memory after |
|---|---|---|---|---|---|
| v00-baseline | `20261113T091752Z-v00-89cb` | 703 MB | 423 MB | 57 s | 92.7 MB |
| v29 | `20261113T092511Z-v29-4df0` | 665 MB | 398 MB | 104 s | 141.9 MB |
| v00-baseline | `20261113T093230Z-v00-9a26` | 856 MB | 847 MB | 57 s | 92.7 MB |
| v29 | `20261113T093950Z-v29-f936` | 1,735 MB | 1,720 MB | 122 s | 141.9 MB |

Two of the three v29 runs peaked at 1.5 to 1.7 GB of Power Query memory, one stayed at the baseline level. v00-baseline has not gone above 847 MB in any run. So converting the keys to text probably raises the Power Query peak, but by a varying amount. CPU was about twice the baseline in the two runs of 2026-11-13, but not in the first run (56 s). The model in memory is the same in every run: 141.9 MB against 92.7 MB.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 642 | 459 | 1.4 min | 69 MB | 141.9 MB |
| Pro | 1M | refreshed |  |  | 0.7 min |  |  |

Runs: `results/harness/20261117T064100Z-v29-0b2c/`.

## F2 and F64 gap pass (2026-11-18)

Refreshed on F2 with the 1M data in 1.3 min. In memory after refresh: 141.9 MB. F2 has no workspace monitoring, so there is no peak; the F64 and PPU peaks are well below the F2 limit of about 3,066 MB, as finding 9 predicts.

Run: `results/harness/20261118T131615Z-v29-6b36/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | refreshed |  |  | 1.0 min | 142 MB |
| F64 | 1M | 3 | refreshed | 766 (665 to 5,967) | 698 (398 to 5,922) | 1.0 (0.5 to 1.0) min | 142 MB |
| PPU | 1M | 3 | refreshed | 728 (607 to 729) | 574 (336 to 698) | 1.0 (0.9 to 1.9) min | 142 MB |
| Pro | 1M | 3 | refreshed |  |  | 0.8 (0.7 to 0.8) min |  |
| F64 | 10M | 3 | refreshed | 2,267 (2,254 to 2,609) | 1,705 (1,597 to 1,939) | 9.1 (8.9 to 10.7) min | 1,148 MB |
| PPU | 10M | 3 | refreshed | 1,973 (1,903 to 1,986) | 1,716 (1,703 to 1,771) | 8.6 (8.5 to 9.1) min | 1,148 MB |
| Pro | 10M | 1 | refreshed |  |  | 6.7 min |  |

## Parallelism and the single high readings (F64, 2026-11-24)

In the repeat pass one of three runs of v24, v29 and v32 peaked far above the other two, almost all of it Power Query. To see whether that comes from Power Query evaluations overlapping, queue `cf27e5d0` refreshed v24, v29 and v32 at `maxParallelism` 1 and 6, alternating, 5 runs each.

| Parallelism | Runs | Peak MB | Power Query MB | Duration |
|---|---|---|---|---|
| 1 | 5 | 747 (661 to 776) | 436 (351 to 462) | 0.58 min |
| 6 | 5 | 666 (601 to 1,343) | 400 (351 to 1,304) | 0.51 min |

At 1 the Power Query peak stays within a narrow band in every run of all three models (351 to 462 MB). At 6 it ranges from 271 to 1,304 MB, and the two high readings (v29 1,343 MB, v24 767 MB) are at 6. The median peak at 1 is 10 to 20 percent higher than at 6. The large single readings of the repeat pass (v29 5,967 MB) did not come back in 15 runs at 6, so this test does not show what caused them.
