# v20-pq-sort

The baseline plus two sorts of the Sales table in Power Query. Nothing else changes.

## What changed vs baseline

In the `Sales` query:

- right after reading the file, the full table is sorted by order date (descending), order number and line number
- after the type step, it is sorted again by customer

The loaded table has the same rows and columns as the baseline. Only the order differs, and the order does not matter to the model.

## Hypothesis

A sort cannot stream. Power Query has to read all 2.35M rows into memory before it returns the first one, which costs about as much as a `Table.Buffer`. In the v99 diagnostic runs, v99o (v99m plus these sorts and a sort of Product) failed on F2 while v99m refreshed. That model also had eight calculated columns, bidirectional relationships and auto date/time. This run tests whether the sorts alone take the clean baseline off F2.

## Expected effect

- Model size: same as baseline.
- Peak refresh memory: higher than baseline, by roughly the size of the decoded Sales table in the mashup engine, once or twice.
- Duration: somewhat higher than baseline.

## How to read the result

- If it fails on F2, one common Power Query step is enough to push a well-built model of this size off the smallest capacity.
- If it refreshes, the sorts only fail F2 together with the rest of v99m.

## Results

| Capacity | Data | Run | Result | Peak MB | Power Query MB | Duration | Details |
|---|---|---|---|---|---|---|---|
| F64 | 1M | manual, 2026-11-06 | refreshed | 5,229 | 4,965 | 8.6 min | service size 72 MB |
| F2 | 1M | manual, 2026-11-06 | failed | | | | consumed memory not recorded |
| F2 | 1M | harness, 2026-11-10 | failed | | | 1.2 min | resource governance: consumed 3,179 MB, limit 3,067 MB, database size before command 4 MB |
| F64 | 1M | harness, 2026-11-10 | refreshed | 5,269 | 5,043 | 1.8 min | service size 72 MB |

The harness run is within 1% of the manual run on F64 (5,269 vs 5,229 MB). On the same day v00 peaked at 623 MB, so the two sorts add about 4,650 MB. The peak is above the F2 limit and just above the documented F16 limit (5,120 MB). The duration differs a lot from the manual run (1.8 vs 8.6 min), the peak does not.

The two sorts alone take the baseline off F2. The loaded table is identical to the baseline, only the row order differs, so the extra memory is used by Power Query during the refresh and none of it stays in the model.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 5,219 | 5,008 | 6.2 min | 72 MB | 91.9 MB |
| Pro | 1M | refreshed |  |  | 8.0 min |  |  |

Runs: `results/harness/20261117T085534Z-v20-9632/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,120 MB at failure |  |  |  |  |
| F64 | 1M | 3 | refreshed | 5,187 (5,176 to 5,200) | 4,940 (4,910 to 4,994) | 4.8 (3.5 to 7.0) min | 92 MB |
| PPU | 1M | 3 | refreshed | 5,105 (4,951 to 5,156) | 4,894 (4,763 to 4,918) | 6.0 (5.3 to 13.7) min | 92 MB |
| Pro | 1M | 3 | refreshed |  |  | 6.7 (6.2 to 7.1) min |  |
| F64 | 10M | 3 | failed, memory limit; consumed 25,533 (25,525 to 25,650) MB at failure |  |  |  |  |
| Pro | 10M | 1 | no result, the harness stopped waiting |  |  |  |  |

## Data source (F64-NE, 2026-11-20 to 23)

The same model refreshed from other sources through the `SourceType` parameter, all on one capacity, F64-NE (finding 13 in `docs/lab-findings.md`). Parquet is the source of every other result in this README.

| Source | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| Parquet | 1M | 5 | refreshed | 5,185 (4,610 to 5,281) | 4,918 (4,559 to 5,041) | 13.1 (9.4 to 16.2) min | 92 MB |
| Parquet without buffer | 1M | 3 | refreshed | 5,191 (5,137 to 5,199) | 4,926 (4,923 to 4,955) | 12.9 (3.1 to 15.0) min | 92 MB |
| CSV | 1M | 3 | refreshed | 7,198 (7,121 to 7,205) | 6,943 (6,867 to 6,948) | 10.6 (10.1 to 15.0) min | 92 MB |
| SQL | 1M | 3 | refreshed | 3,895 (3,890 to 3,960) | 3,682 (3,672 to 3,744) | 8.2 (6.7 to 8.5) min | 92 MB |
| Parquet | 10M | 1 | failed, memory limit; consumed 25,522 MB at failure |  |  |  |  |
| CSV | 10M | 1 | failed, memory limit; consumed 25,596 MB at failure |  |  |  |  |
| SQL | 10M | 1 | failed, memory limit; consumed 25,539 MB at failure |  |  |  |  |
| CSV on F2 | 1M | 1 | failed, memory limit; consumed 3,417 MB at failure |  |  |  |  |
| SQL on F2 | 1M | 1 | failed, memory limit; consumed 3,106 MB at failure |  |  |  |  |

## Parallelism (2026-11-23 to 24)

Enhanced refresh with `maxParallelism` 1, 2 and 6 (every earlier run used 6). F64 queue `5ac6445b`, 3 runs per setting, spread over three rounds; F2 queue `443bc500`, one run per setting, from an empty model; PPU queue `c166545c` (2026-11-24 to 25), 3 runs per setting. Medians, with the range.

| Capacity | Parallelism | Runs | Result | Peak MB | Power Query MB | Duration |
|---|---|---|---|---|---|---|
| F64 | 1 | 3 | refreshed | 5,092 (5,066 to 5,313) | 4,915 (4,906 to 5,128) | 3.5 (1.8 to 11.3) min |
| F64 | 2 | 3 | refreshed | 5,122 (5,104 to 5,292) | 4,892 (4,891 to 5,070) | 3.6 (1.7 to 9.1) min |
| F64 | 6 | 3 | refreshed | 5,202 (5,142 to 5,288) | 4,981 (4,935 to 5,069) | 3.7 (2.4 to 3.9) min |
| F2 | 1 | 1 | failed, memory limit; consumed 3,161 MB at failure | | | |
| F2 | 2 | 1 | failed, memory limit; consumed 3,713 MB at failure | | | |
| PPU | 1 | 3 | refreshed | 5,207 (5,177 to 5,247) | 4,972 (4,968 to 5,081) | 3.6 (3.3 to 4.5) min |
| PPU | 2 | 3 | refreshed | 5,144 (5,122 to 5,234) | 4,916 (4,896 to 4,972) | 5.7 (3.7 to 12.7) min |
| PPU | 6 | 3 | refreshed | 5,164 (5,138 to 5,215) | 4,919 (4,874 to 4,962) | 5.9 (4.6 to 6.0) min |

Parallelism does not change the peak: the two sorts run in one Power Query evaluation of the Sales query, and fewer queries at a time do not make that evaluation smaller. On F2 it fails at parallelism 1 as at 6.
