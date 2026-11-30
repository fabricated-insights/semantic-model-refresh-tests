# v99k-no-buffers

Diagnostic run K for v99-kitchen-sink. It is v99a without its last two `Table.Buffer` steps.

## What changed vs v99a

- `Sales`: the `Table.Buffer` after the full-table sort is removed. The sort stays.
- `Customer Stats`: the `Table.Buffer` before the Group By is removed. The Group By stays.

No query evaluated during refresh uses `Table.Buffer` now. `fnLoadParquet` keeps its `Binary.Buffer` of the downloaded file, the same as the baseline, which refreshes on F2. `Sales Flat` (not loaded) and `Unused Heavy Query` (commented out) still contain `Table.Buffer`, but refresh never evaluates them.

Everything else is identical to v99a:

- staging queries that turn every column into text, with types converted late
- full-table sorts in `Sales` and the Group By over the full fact in `Customer Stats`
- high-cardinality columns `Sales[Order Line]` and `Sales[Order DateTime]`
- eight calculated columns on Sales (RELATED, CALCULATE with ALLEXCEPT, RANKX, text concatenation)
- bidirectional relationships, many-to-many to `Customer Stats`, auto date/time

## Why this run

v99a refreshed on F64 but failed on F2 at 3,099 MB, only 34 MB over the 3,065 MB limit. Earlier runs showed one `Table.Buffer` on the Sales staging data was enough to fail F64, so the two remaining buffers are the first suspect.

## How to read the result

- If K refreshes on F2, the two buffers pushed v99a over the limit, and the model antipatterns in it fit on F2.
- If K fails on F2, the cost is in the model and the other Power Query steps: calculated columns, auto date/time, text staging, sorts and Group By. The next split would be calculated columns versus Power Query steps.

## Results

| Capacity | Result | Details |
|---|---|---|
| F64 | refreshed | |
| F2 | failed | consumed memory not recorded yet |

Removing the buffers was not enough. What remains in v99a, without any `Table.Buffer`, still does not fit in the 3 GB limit on F2.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 13,038 | 12,936 | 31 min | 185 MB | 232.6 MB |
| Pro | 1M | refreshed |  |  | 16 min |  |  |

Runs: `results/harness/20261116T225204Z-v99k-aeca/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,080 MB at failure |  |  |  |  |
| F64 | 1M | 3 | refreshed | 13,034 (12,864 to 13,141) | 12,915 (12,742 to 13,036) | 14.0 (8.0 to 24.9) min | 233 MB |
| PPU | 1M | 3 | refreshed | 13,152 (13,049 to 13,231) | 13,054 (12,931 to 13,108) | 15.8 (8.4 to 26.6) min | 233 MB |
| Pro | 1M | 3 | refreshed |  |  | 15.4 (15.1 to 18.4) min |  |

## Data source (F64-NE, 2026-11-20 to 23)

The same model refreshed from other sources through the `SourceType` parameter, all on one capacity, F64-NE (finding 13 in `docs/lab-findings.md`). Parquet is the source of every other result in this README.

| Source | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| SQL | 1M | 3 | refreshed | 10,580 (10,447 to 10,620) | 10,470 (10,334 to 10,497) | 20.8 (18.4 to 22.4) min | 233 MB |
| SQL on F2 | 1M | 1 | failed, memory limit; consumed 3,324 MB at failure |  |  |  |  |

## Parallelism (2026-11-23 to 24)

Enhanced refresh with `maxParallelism` 1, 2 and 6 (every earlier run used 6). F64 queue `5ac6445b`, 3 runs per setting, spread over three rounds; F2 queue `443bc500`, one run per setting, from an empty model; PPU queue `c166545c` (2026-11-24 to 25), 3 runs per setting. Medians, with the range.

| Capacity | Parallelism | Runs | Result | Peak MB | Power Query MB | Duration |
|---|---|---|---|---|---|---|
| F64 | 1 | 3 | refreshed | 8,561 (8,505 to 8,627) | 8,230 (8,174 to 8,263) | 5.4 (5.0 to 5.9) min |
| F64 | 2 | 3 | refreshed | 13,188 (12,975 to 14,220) | 13,120 (12,928 to 14,099) | 9.4 (3.5 to 13.7) min |
| F64 | 6 | 3 | refreshed | 12,954 (12,902 to 13,015) | 12,841 (12,779 to 12,939) | 9.1 (7.1 to 9.8) min |
| PPU | 1 | 3 | refreshed | 8,169 (8,148 to 8,485) | 7,891 (7,875 to 8,110) | 19.8 (19.8 to 32.3) min |
| PPU | 2 | 3 | refreshed | 12,897 (12,731 to 14,032) | 12,785 (12,680 to 13,958) | 22.7 (6.5 to 29.2) min |
| PPU | 6 | 3 | refreshed | 12,910 (12,905 to 12,975) | 12,801 (12,783 to 12,852) | 21.6 (19.9 to 25.0) min |

At parallelism 1 the peak is a third lower than at 2 or 6, which are the same. So at most two of its heavy queries overlap at parallelism 6. Durations vary too much between runs to compare.

PPU shows the same: 8,169 MB at 1 against about 12.9 GB at 2 and 6.
