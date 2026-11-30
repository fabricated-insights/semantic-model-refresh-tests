# v99f-calc-tables

Diagnostic run F for v99-kitchen-sink. It is v99e plus three of v99's four calculated tables. `Sales Copy` is left out on purpose.

## What changed vs v99e

- `Sales Summary`: SUMMARIZECOLUMNS by customer, year and category with three measures. Roughly 1M rows.
- `Product Date Grid`: CROSSJOIN of all 2,517 products and all 4,018 dates, 10.1M rows. Knob `FirstYear` is 2016, which keeps all of it.
- `Calendar Auto`: second date table from CALENDARAUTO, related to `Sales Flat[Order Date]` as in v99. Because that column is now on the many side of a relationship, it no longer gets a local date table.

The DAX is unchanged from v99. `Sales Summary` and `Product Date Grid` have no columns in TMDL, so refresh once in Desktop before publishing so the engine creates them.

## Results so far

| Run | What it adds | F64 |
|---|---|---|
| v99 | everything | failed, cancelled at 25,599 MB |
| v99a | v99 without calculated tables, flat table, staging buffers, unused query | refreshed |
| v99d first version | v99a plus `Sales Flat`, staging buffers, unused query | failed, cancelled at 25,598 MB |
| v99d | v99a plus unused query | refreshed (3 times) |
| v99e | v99d plus `Sales Flat` loaded | refreshed |
| v99f | v99e plus three calculated tables | refreshed |

## How to read the result

- If F fails on F64, one of these three tables, most likely the crossjoin, costs more than the headroom v99e left.
- If F refreshes, the remaining parts of v99 are `Sales Copy` and the staging buffers. The next run adds `Sales Copy` with `CopyCount = 1`.
- Peak of F minus peak of v99e is the cost of the three tables together.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 22,870 | 22,756 | 23 min | 361 MB | 491.7 MB |
| Pro | 1M | refreshed |  |  | 27 min |  |  |

Runs: `results/harness/20261117T123951Z-v99f-bc92/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,240 MB at failure |  |  |  |  |
| F64 | 1M | 3 | refreshed | 22,896 (22,863 to 22,929) | 22,767 (22,757 to 22,777) | 15.5 (11.3 to 36.9) min | 492 MB |
| PPU | 1M | 3 | refreshed | 22,841 (22,819 to 23,156) | 22,719 (22,667 to 23,013) | 24.6 (23.3 to 28.0) min | 492 MB |
| Pro | 1M | 1 | refreshed |  |  | 18.4 min |  |
