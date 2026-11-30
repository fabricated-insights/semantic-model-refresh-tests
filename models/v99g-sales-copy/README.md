# v99g-sales-copy

Diagnostic run G for v99-kitchen-sink. It is v99f plus `Sales Copy` with one copy.

## What changed vs v99f

- `Sales Copy`: ADDCOLUMNS over all of Sales, including its eight calculated columns, plus six RELATED columns. Knob `CopyCount` is 1, so 2.35M rows. v99 used 2.

The DAX is otherwise unchanged from v99. `Sales Copy` has no columns in TMDL, so refresh once in Desktop before publishing so the engine creates them. With auto date/time on, Desktop may also add local date tables for its three date columns.

After this run, the only difference between this model and v99 is `CopyCount` (1 here, 2 in v99) and the `Table.Buffer` steps in `stg Sales` and `stg Customer`.

## Results so far

| Run | What it adds | F64 |
|---|---|---|
| v99 | everything | failed, cancelled at 25,599 MB |
| v99a | v99 without calculated tables, flat table, staging buffers, unused query | refreshed |
| v99d first version | v99a plus `Sales Flat`, staging buffers, unused query | failed, cancelled at 25,598 MB |
| v99d | v99a plus unused query | refreshed (3 times) |
| v99e | v99d plus `Sales Flat` loaded | refreshed |
| v99f | v99e plus `Sales Summary`, `Product Date Grid`, `Calendar Auto` | refreshed |
| v99g | v99f plus `Sales Copy`, one copy | refreshed |

## How to read the result

- If G fails on F64, one copy of Sales as a calculated table needs more than the headroom v99f left.
- If G refreshes, the next step is v99g plus the staging buffers. If that fails, the buffers were behind both 25 GB failures, and `Sales Copy` was not.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 22,919 | 22,778 | 14 min | 536 MB | 662.8 MB |
| Pro | 1M | refreshed |  |  | 17 min |  |  |

Runs: `results/harness/20261117T205356Z-v99g-13db/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,101 MB at failure |  |  |  |  |
| F64 | 1M | 3 | refreshed | 22,930 (22,858 to 22,952) | 22,816 (22,741 to 22,818) | 12.7 (11.1 to 18.0) min | 663 (661 to 663) MB |
| PPU | 1M | 3 | refreshed | 22,945 (22,918 to 23,123) | 22,803 (22,794 to 23,000) | 36.7 (19.9 to 37.7) min | 663 MB |
| Pro | 1M | 1 | refreshed |  |  | 15.4 min |  |
