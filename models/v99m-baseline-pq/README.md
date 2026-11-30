# v99m-baseline-pq

Diagnostic run M for v99-kitchen-sink. It is v99k with the Power Query of the baseline.

## What changed vs v99k

- `Sales`, `Customer`, `Product`, `Store` and `Date` load with the same queries as v00-baseline: read the Parquet file, rename, select, set types. No conversion to text, no sorts, no late types.
- The staging queries `stg Sales`, `stg Customer`, `stg Product`, `stg Store` and `stg Date` are removed. So are the not-loaded `Sales Flat` and `Unused Heavy Query`.
- `Sales[Order Line]` and `Sales[Order DateTime]` are removed, together with the local date table of `Order DateTime`.
- `Customer Stats` and its many-to-many relationship to Sales are removed. It is a Group By in Power Query, so it belongs to this half of the split.
- `Date[End of Month]` comes from Power Query, as in the baseline.

Kept from v99k:

- all eight calculated columns on Sales (RELATED, RANKX, text concatenation, CALCULATE with ALLEXCEPT). None of them uses the removed columns.
- bidirectional relationships from Sales to Customer, Product and Store
- auto date/time, with local date tables for `Customer[Birthday]`, `Store[Open Date]` and `Store[Close Date]`
- `Binary.Buffer` in `fnLoadParquet`, as in the baseline

## Why this run

See v99l. L removes the calculated columns, M removes the Power Query antipatterns. Run both on F2 and read them together.

## How to read the result

| L on F2 | M on F2 | Meaning |
|---|---|---|
| refreshes | fails | the calculated columns push the refresh over 3 GB |
| fails | refreshes | the Power Query steps push the refresh over 3 GB |
| refreshes | refreshes | neither alone is enough, the two together are |
| fails | fails | the cause is in what both keep: relationships, auto date/time, or the remaining columns |

If M refreshes, part of the difference also comes from the two high-cardinality columns, because they are created in Power Query and removed here.

## Results

| Capacity | Result | Details |
|---|---|---|
| F64 | refreshed | |
| F2 | refreshed | |

The eight calculated columns on Sales, the bidirectional relationships and auto date/time fit on F2 together. Swapping in the baseline Power Query is enough to bring v99k under the 3 GB limit.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 770 | 589 | 1.1 min | 102 MB | 136.1 MB |
| Pro | 1M | refreshed |  |  | 0.9 min |  |  |

Runs: `results/harness/20261117T123951Z-v99m-5113/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | refreshed |  |  | 1.3 min | 136 MB |
| F64 | 1M | 3 | refreshed | 625 (625 to 801) | 439 (270 to 722) | 1.1 (0.7 to 1.3) min | 136 MB |
| PPU | 1M | 3 | refreshed | 766 (625 to 829) | 457 (411 to 665) | 1.2 (1.1 to 1.2) min | 136 MB |
| Pro | 1M | 3 | refreshed |  |  | 0.9 (0.9 to 1.1) min |  |
| F64 | 10M | 3 | refreshed | 1,718 (1,717 to 2,532) | 1,408 (1,197 to 1,877) | 10.8 (10.7 to 11.0) min | 1,033 MB |
| PPU | 10M | 3 | refreshed | 1,717 (1,717 to 1,909) | 1,409 (1,195 to 1,476) | 11.1 (10.9 to 11.8) min | 1,033 MB |
| Pro | 10M | 1 | refreshed |  |  | 8.3 min |  |

## Data source (F64-NE, 2026-11-20 to 23)

The same model refreshed from other sources through the `SourceType` parameter, all on one capacity, F64-NE (finding 13 in `docs/lab-findings.md`). Parquet is the source of every other result in this README.

| Source | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| Parquet | 1M | 6 | refreshed | 800 (701 to 892) | 716 (418 to 869) | 1.2 (1.1 to 1.2) min | 136 MB |
| Parquet without buffer | 1M | 3 | refreshed | 1,130 (589 to 1,927) | 1,112 (234 to 1,903) | 1.2 (1.1 to 1.2) min | 136 MB |
| CSV | 1M | 3 | refreshed | 453 (452 to 794) | 190 (184 to 770) | 2.2 (2.2 to 2.3) min | 136 MB |
| SQL | 1M | 3 | refreshed | 580 (521 to 979) | 551 (470 to 970) | 2.1 (1.5 to 2.2) min | 136 MB |
| CSV on F2 | 1M | 1 | refreshed |  |  | 3.6 min |  |
| SQL on F2 | 1M | 1 | refreshed |  |  | 2.7 min |  |
