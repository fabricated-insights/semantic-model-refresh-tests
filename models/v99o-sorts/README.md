# v99o-sorts

Diagnostic run O for v99-kitchen-sink. It is v99m plus the sorts from v99k.

## What changed vs v99m

- `Sales` sorts the full table by order date, order number and line number right after reading the file, and sorts it again by customer at the end.
- `Product` sorts by product name before the type step.

The sorts run on typed columns here. In v99k they ran on text.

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
| PPU | 1M | refreshed | 5,182 | 4,917 | 12 min | 99 MB | 133.8 MB |
| Pro | 1M | refreshed |  |  | 6.8 min |  |  |

Runs: `results/harness/20261117T150225Z-v99o-c4ef/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,265 MB at failure |  |  |  |  |
| F64 | 1M | 3 | refreshed | 5,307 (5,205 to 5,340) | 5,001 (4,919 to 5,062) | 4.0 (2.6 to 4.5) min | 134 MB |
| PPU | 1M | 3 | refreshed | 5,290 (5,288 to 5,329) | 4,986 (4,945 to 5,039) | 7.0 (6.4 to 14.9) min | 134 MB |
| Pro | 1M | 3 | refreshed |  |  | 7.8 (4.3 to 10.8) min |  |

## Data source (F64-NE, 2026-11-20 to 23)

The same model refreshed from other sources through the `SourceType` parameter, all on one capacity, F64-NE (finding 13 in `docs/lab-findings.md`). Parquet is the source of every other result in this README.

| Source | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| Parquet | 1M | 5 | refreshed | 5,215 (5,206 to 5,377) | 4,917 (4,901 to 5,031) | 14.2 (4.0 to 15.7) min | 134 MB |
| Parquet without buffer | 1M | 3 | refreshed | 5,226 (5,202 to 5,247) | 4,907 (4,858 to 4,938) | 13.3 (12.4 to 15.3) min | 134 MB |
| CSV | 1M | 3 | refreshed | 7,340 (7,338 to 7,344) | 7,003 (6,994 to 7,006) | 8.3 (7.9 to 8.4) min | 134 MB |
| SQL | 1M | 3 | refreshed | 3,973 (3,960 to 3,987) | 3,679 (3,670 to 3,690) | 8.1 (6.7 to 9.2) min | 134 MB |
| Parquet | 10M | 1 | failed, memory limit; consumed 25,554 MB at failure |  |  |  |  |
| CSV | 10M | 1 | failed, memory limit; consumed 25,546 MB at failure |  |  |  |  |
| SQL | 10M | 1 | failed, memory limit; consumed 25,500 MB at failure |  |  |  |  |
| CSV on F2 | 1M | 1 | failed, memory limit; consumed 3,305 MB at failure |  |  |  |  |
| SQL on F2 | 1M | 1 | failed, memory limit; consumed 3,161 MB at failure |  |  |  |  |
