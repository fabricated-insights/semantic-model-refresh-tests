# v99a-no-big-calc-tables

Diagnostic run A for v99-kitchen-sink.

v99 failed on F64: the refresh was cancelled at 25,599 MB against a 25,593 MB limit. This variant strips v99 down to find out how much of that peak comes from the calculated tables and the flat table.

## What changed vs v99

Removed or disabled:

- Calculated tables `Sales Copy`, `Sales Summary`, `Product Date Grid` and `Calendar Auto` are removed from the model.
- `Sales Flat` is no longer loaded. Its query stays in the file as a not-loaded query, so it is never evaluated.
- `Table.Buffer` is removed from `stg Sales` and `stg Customer`.
- `Unused Heavy Query` is commented out and returns 1.

Kept from v99:

- Staging queries that turn every column into text, with types converted late.
- Sort and `Table.Buffer` on the full fact in `Sales`, and the Group By in `Customer Stats`.
- High-cardinality columns `Sales[Order Line]` and `Sales[Order DateTime]`.
- All eight calculated columns on `Sales` (RELATED, CALCULATE, RANKX, text concatenation) and `Date[End of Month]`.
- Bidirectional relationships from Sales to Customer, Product and Store, and the many-to-many to `Customer Stats`.
- Auto date/time on. Desktop created local date tables for `Customer[Birthday]`, `Sales[Order DateTime]`, `Store[Open Date]` and `Store[Close Date]`.

## How to read the result

- If A refreshes on F64, its peak is the cost of everything except the removed tables. v99's 25 GB or more minus this peak is the cost of the calculated tables and the flat table together.
- If A also refreshes on F2, the calculated columns, relationships and Power Query steps alone do not push the peak past 3 GB.
- If A fails on F64, the main cost is in what is left, most likely the calculated columns on Sales.

## Results

| Capacity | Result | Details |
|---|---|---|
| F64 | refreshed | |
| F2 | failed | cancelled at 3,099 MB, limit 3,065 MB, database size before command 6 MB |

v99d to v99j all contain everything in v99a, so they are expected to fail on F2 as well. They were not run there.

v99a still has two `Table.Buffer` steps in loaded queries: after the sort in `Sales` and at the start of `Customer Stats`.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 16,045 | 15,926 | 21 min | 185 MB | 232.6 MB |
| Pro | 1M | refreshed |  |  | 29 min |  |  |

Runs: `results/harness/20261117T055553Z-v99a-92f3/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,461 MB at failure |  |  |  |  |
| F64 | 1M | 3 | refreshed | 16,022 (16,013 to 16,034) | 15,940 (15,914 to 15,957) | 15.0 (4.8 to 15.9) min | 233 MB |
| PPU | 1M | 3 | refreshed | 16,117 (16,020 to 16,162) | 16,008 (15,897 to 16,052) | 16.3 (11.0 to 26.7) min | 233 MB |
| Pro | 1M | 3 | refreshed |  |  | 18.4 (15.6 to 19.4) min |  |
