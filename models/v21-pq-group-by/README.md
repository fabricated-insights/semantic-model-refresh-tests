# v21-pq-group-by

The baseline plus one summary table built with a Group By in Power Query. Nothing else changes.

## What changed vs baseline

- New loaded table `Customer Stats`: reads `sales.parquet` and groups all 2.35M lines by customer and year. Per group it computes a distinct count of orders, a row count and the sales amount. It loads one row per customer and year with sales.
- Many-to-many relationship from `Sales[CustomerKey]` to `Customer Stats[CustomerKey]`, because a customer appears once per year.

The query is the same as in v99q.

## Hypothesis

A Group By cannot stream either. Power Query has to read the whole fact table and keep every group, with its rows for the distinct count, until the last row is read. In the v99 diagnostic runs, v99q (v99m plus this table) failed on F2 while v99m refreshed. This run tests whether the table alone takes the clean baseline off F2.

## Expected effect

- Model size: baseline plus a few MB for the summary table.
- Peak refresh memory: higher than baseline. The Sales file is also read a second time, once for `Sales` and once for `Customer Stats`.
- Duration: higher than baseline.

## How to read the result

- If it fails on F2, one ordinary summary table in Power Query is enough to push a well-built model of this size off the smallest capacity.
- If it refreshes, the Group By only fails F2 together with the rest of v99m.

## Results

| Capacity | Result | Details |
|---|---|---|
| F64 | refreshed | |
| F2 | failed | consumed memory not recorded |

One summary table built with a Group By in Power Query takes the baseline off F2. The table itself is small; the memory is used while Power Query groups the full Sales table.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 3,582 | 3,338 | 1.6 min | 84 MB | 118.6 MB |
| Pro | 1M | refreshed |  |  | 1.7 min |  |  |

Runs: `results/harness/20261117T091313Z-v21-add0/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,108 MB at failure |  |  |  |  |
| F64 | 1M | 3 | refreshed | 3,992 (3,444 to 4,016) | 3,695 (3,249 to 3,741) | 0.7 (0.7 to 1.3) min | 119 MB |
| PPU | 1M | 3 | refreshed | 3,478 (3,469 to 3,500) | 3,305 (3,291 to 3,315) | 1.8 (1.3 to 3.6) min | 119 MB |
| Pro | 1M | 3 | refreshed |  |  | 1.5 (1.5 to 3.3) min |  |

## Data source (F64-NE, 2026-11-20 to 23)

The same model refreshed from other sources through the `SourceType` parameter, all on one capacity, F64-NE (finding 13 in `docs/lab-findings.md`). Parquet is the source of every other result in this README.

| Source | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| Parquet | 1M | 6 | refreshed | 3,466 (3,410 to 3,805) | 3,276 (3,232 to 3,525) | 1.6 (1.2 to 2.4) min | 119 MB |
| Parquet without buffer | 1M | 3 | refreshed | 3,464 (3,398 to 3,480) | 3,286 (3,218 to 3,303) | 2.1 (1.8 to 2.2) min | 119 MB |
| CSV | 1M | 3 | refreshed | 5,522 (5,517 to 5,524) | 5,271 (5,253 to 5,275) | 2.9 (2.6 to 3.9) min | 119 MB |
| SQL | 1M | 3 | refreshed | 2,761 (2,743 to 2,805) | 2,463 (2,460 to 2,517) | 1.5 (1.4 to 1.6) min | 119 MB |
| Parquet | 10M | 1 | failed, memory limit; consumed 25,485 MB at failure |  |  |  |  |
| CSV | 10M | 1 | failed, memory limit; consumed 25,504 MB at failure |  |  |  |  |
| SQL | 10M | 1 | refreshed | 25,255 | 24,109 | 26.0 min | 954 MB |
| CSV on F2 | 1M | 1 | failed, memory limit; consumed 3,176 MB at failure |  |  |  |  |
| SQL on F2 | 1M | 1 | refreshed |  |  | 1.8 min |  |

## Parallelism (2026-11-23 to 24)

Enhanced refresh with `maxParallelism` 1, 2 and 6 (every earlier run used 6). F64 queue `5ac6445b`, 3 runs per setting, spread over three rounds; F2 queue `443bc500`, one run per setting, from an empty model; PPU queue `c166545c` (2026-11-24 to 25), 3 runs per setting. Medians, with the range.

| Capacity | Parallelism | Runs | Result | Peak MB | Power Query MB | Duration |
|---|---|---|---|---|---|---|
| F64 | 1 | 3 | refreshed | 3,411 (3,379 to 3,483) | 3,290 (3,285 to 3,325) | 1.4 (1.3 to 2.5) min |
| F64 | 2 | 3 | refreshed | 3,886 (3,735 to 3,891) | 3,620 (3,530 to 3,642) | 0.7 (0.7 to 1.3) min |
| F64 | 6 | 3 | refreshed | 3,456 (3,443 to 3,499) | 3,274 (3,258 to 3,274) | 0.7 (0.7 to 1.4) min |
| F2 | 1 | 1 | failed, memory limit; consumed 3,314 MB at failure | | | |
| F2 | 2 | 1 | failed, memory limit; consumed 3,152 MB at failure | | | |
| PPU | 1 | 3 | refreshed | 3,413 (3,395 to 3,501) | 3,256 (3,243 to 3,348) | 2.9 (2.4 to 3.1) min |
| PPU | 2 | 3 | refreshed | 3,519 (3,455 to 3,540) | 3,342 (3,271 to 3,363) | 1.9 (1.4 to 2.1) min |
| PPU | 6 | 3 | refreshed | 3,469 (3,426 to 3,518) | 3,285 (3,252 to 3,341) | 1.4 (1.3 to 2.1) min |

Parallelism does not take the peak under F2's limit: the Group By is one Power Query evaluation of about 3.3 GB. The higher median at 2 is within the run to run spread of finding 12.
