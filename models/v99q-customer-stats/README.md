# v99q-customer-stats

Diagnostic run Q for v99-kitchen-sink. It is v99m plus `Customer Stats` from v99k.

## What changed vs v99m

- New loaded table `Customer Stats`: reads `sales.parquet` and groups all 2.35M lines by customer and year, with a distinct count of orders, a row count and the sales amount.
- Many-to-many relationship from `Sales[CustomerKey]` to `Customer Stats[CustomerKey]`.

In v99k the table read the text staging query `stg Sales`. Here it reads the Parquet file directly, so this run measures the Group By without the text conversion.

## Why this run

v99m (v99k with the baseline Power Query) refreshed on F2. v99l (v99k without the calculated columns) failed on F2 at 3,146 MB. So the Power Query half of v99k is enough to fail F2. v99n to v99q each start from v99m and add back one of its four parts:

| Model | Adds back |
|---|---|
| v99n-text-staging | staging queries that turn every column into text, types converted late |
| v99o-sorts | full sorts of Sales and the sort of Product |
| v99p-high-cardinality | `Sales[Order Line]` and `Sales[Order DateTime]` with its local date table |
| v99q-customer-stats | `Customer Stats`, a Group By over the full Sales fact, and its many-to-many relationship |

All four keep what v99m has: the eight calculated columns on Sales, bidirectional relationships, auto date/time and `Binary.Buffer` in `fnLoadParquet`.

## How to read the result

- If exactly one of n to q fails on F2, that part alone is enough to push this model over 3 GB.
- If several fail, each of them is enough on its own.
- If none fails, it takes a combination. In v99k, `stg Sales` (text) feeds both `Sales` and `Customer Stats`, and the sorts and new columns run on text, so the parts make each other more expensive.

## Results

| Capacity | Result | Details |
|---|---|---|
| F64 | refreshed | |
| F2 | failed | consumed memory not recorded |

Results of the whole split on F2: n refreshed, o failed, p refreshed, q failed. All four refreshed on F64.

The sorts alone and `Customer Stats` alone are each enough to push v99m over 3 GB. Text staging and the high-cardinality columns are not. Sorting and grouping are the two steps here that cannot stream: Power Query has to read the whole Sales table into memory before it returns the first row, which has the same effect as a `Table.Buffer`.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 3,700 | 3,535 | 6.6 min | 114 MB | 162.1 MB |
| Pro | 1M | refreshed |  |  | 1.5 min |  |  |

Runs: `results/harness/20261117T153437Z-v99q-eb8a/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,181 MB at failure |  |  |  |  |
| F64 | 1M | 3 | refreshed | 3,562 (3,550 to 3,572) | 3,329 (3,316 to 3,338) | 0.9 (0.8 to 1.3) min | 162 MB |
| PPU | 1M | 3 | refreshed | 3,511 (3,472 to 3,514) | 3,280 (3,243 to 3,281) | 1.3 (1.3 to 2.7) min | 162 MB |
| Pro | 1M | 3 | refreshed |  |  | 1.4 (1.2 to 1.9) min |  |

## Data source (F64-NE, 2026-11-20 to 23)

The same model refreshed from other sources through the `SourceType` parameter, all on one capacity, F64-NE (finding 13 in `docs/lab-findings.md`). Parquet is the source of every other result in this README.

| Source | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| Parquet | 1M | 6 | refreshed | 3,485 (3,474 to 3,528) | 3,256 (3,240 to 3,312) | 1.9 (1.6 to 2.3) min | 162 MB |
| Parquet without buffer | 1M | 3 | refreshed | 3,435 (3,420 to 3,458) | 3,201 (3,192 to 3,231) | 2.0 (1.8 to 2.1) min | 162 MB |
| CSV | 1M | 3 | refreshed | 5,564 (5,552 to 5,586) | 5,230 (5,223 to 5,267) | 3.9 (2.8 to 3.9) min | 162 MB |
| SQL | 1M | 3 | refreshed | 2,805 (2,773 to 2,806) | 2,463 (2,441 to 2,469) | 1.5 (1.5 to 2.0) min | 162 MB |
| Parquet | 10M | 1 | failed, memory limit; consumed 25,464 MB at failure |  |  |  |  |
| CSV | 10M | 1 | failed, memory limit; consumed 25,466 MB at failure |  |  |  |  |
| SQL | 10M | 2 | failed, memory limit; consumed 25,653 (25,597 to 25,709) MB at failure |  |  |  |  |
| CSV on F2 | 1M | 1 | failed, memory limit; consumed 3,100 MB at failure |  |  |  |  |
| SQL on F2 | 1M | 1 | refreshed |  |  | 2.5 min |  |
