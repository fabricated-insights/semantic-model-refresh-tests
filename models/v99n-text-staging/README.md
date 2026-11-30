# v99n-text-staging

Diagnostic run N for v99-kitchen-sink. It is v99m plus the text staging queries from v99k.

## What changed vs v99m

- New not-loaded queries `stg Sales`, `stg Customer`, `stg Product`, `stg Store` and `stg Date`. Each reads its Parquet file and turns every column into text.
- `Sales`, `Customer`, `Product`, `Store` and `Date` read from the staging queries and convert the types back at the end, with the en-US culture.
- `Date[End of Month]` is a DAX calculated column, as in v99k, because the Date query is the v99k one. It has 4,018 rows.

No sorts, no `Order Line` or `Order DateTime`, no `Customer Stats`.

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
| F2 | refreshed |  |

Results of the whole split on F2: n refreshed, o failed, p refreshed, q failed. All four refreshed on F64.

The sorts alone and `Customer Stats` alone are each enough to push v99m over 3 GB. Text staging and the high-cardinality columns are not. Sorting and grouping are the two steps here that cannot stream: Power Query has to read the whole Sales table into memory before it returns the first row, which has the same effect as a `Table.Buffer`.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 905 | 841 | 9.9 min | 92 MB | 124.3 MB |
| Pro | 1M | refreshed |  |  | 5.2 min |  |  |

Runs: `results/harness/20261117T144201Z-v99n-50ff/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | refreshed |  |  | 8.8 min | 124 MB |
| F64 | 1M | 3 | refreshed | 695 (688 to 803) | 586 (454 to 739) | 10.4 (4.7 to 11.2) min | 124 MB |
| PPU | 1M | 3 | refreshed | 668 (627 to 703) | 566 (531 to 594) | 9.2 (7.1 to 10.0) min | 124 MB |
| Pro | 1M | 3 | refreshed |  |  | 5.5 (5.4 to 7.1) min |  |
| F64 | 10M | 3 | refreshed | 1,734 (1,727 to 1,951) | 1,544 (1,336 to 1,838) | 45.9 (45.8 to 46.6) min | 972 MB |
| Pro | 10M | 1 | refreshed |  |  | 51.7 min |  |

## Data source (F64-NE, 2026-11-20 to 23)

The same model refreshed from other sources through the `SourceType` parameter, all on one capacity, F64-NE (finding 13 in `docs/lab-findings.md`). Parquet is the source of every other result in this README.

| Source | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| SQL | 1M | 3 | refreshed | 545 (467 to 589) | 351 (284 to 562) | 10.4 (8.9 to 11.3) min | 124 MB |
| SQL on F2 | 1M | 1 | refreshed |  |  | 10.6 min |  |
