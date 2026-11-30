# v99p-high-cardinality

Diagnostic run P for v99-kitchen-sink. It is v99m plus the two high-cardinality columns from v99k.

## What changed vs v99m

- `Sales[Order Line]`: order number times 10 plus line number, one distinct value per row.
- `Sales[Order DateTime]`: the order date plus a synthetic time of day derived from the order number.
- Auto date/time creates a local date table for `Order DateTime` again (`LocalDateTable_7a86fc38`), with its relationship.

Both columns are added after the type step, from typed columns. In v99k they were computed from text.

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
| PPU | 1M | refreshed | 1,284 | 1,254 | 1.4 min | 175 MB | 209.0 MB |
| Pro | 1M | refreshed |  |  | 1.0 min |  |  |

Runs: `results/harness/20261117T152826Z-v99p-8e19/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | refreshed |  |  | 1.7 min | 209 MB |
| F64 | 1M | 3 | refreshed | 817 (685 to 1,179) | 404 (271 to 1,147) | 0.8 (0.8 to 1.4) min | 209 MB |
| PPU | 1M | 3 | refreshed | 685 (684 to 686) | 497 (273 to 529) | 1.5 (1.4 to 1.6) min | 209 MB |
| Pro | 1M | 3 | refreshed |  |  | 1.2 (1.0 to 1.6) min |  |
| F64 | 10M | 3 | refreshed | 2,901 (2,855 to 2,902) | 1,194 (1,191 to 1,839) | 12.3 (11.8 to 12.9) min | 2,472 MB |
| PPU | 10M | 3 | refreshed | 2,925 (2,924 to 2,925) | 1,782 (1,194 to 1,871) | 12.6 (12.5 to 14.2) min | 2,472 MB |
| Pro | 10M | 1 | failed, model over 1 GB; size in error 1,131 MB |  |  |  |  |
