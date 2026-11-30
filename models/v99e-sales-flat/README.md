# v99e-sales-flat

Diagnostic run E for v99-kitchen-sink. It is v99d plus one change: `Sales Flat` is loaded into the model.

## What changed vs v99d

- `Sales Flat` is loaded: Sales merged with Customer, Product, Store and Date in Power Query, 2.35M rows, 30 columns. Most columns stay text, and `Order Line Key` is a concatenated text key with one distinct value per row. The query sorts and buffers the full result before loading.
- Auto date/time is on, so `Sales Flat[Order Date]` gets its own local date table.

The staging queries `stg Sales` and `stg Customer` stay unbuffered, as in v99a and v99d.

## Why this run

The first version of v99d loaded `Sales Flat` and also buffered the staging queries. It failed on F64, cancelled at 25,598 MB. v99d without both refreshed. This run puts back only `Sales Flat`.

## How to read the result

- If E fails on F64, loading `Sales Flat` alone pushes refresh memory past 25 GB.
- If E refreshes, the staging buffers caused the earlier failure, or only the combination did. Peak of E minus peak of v99d is then the cost of the flat table.
- Duration and CU of E minus v99d show the Power Query cost of the merges, sort and buffer.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 23,382 | 23,276 | 22 min | 323 MB | 459.7 MB |
| Pro | 1M | refreshed |  |  | 57 min |  |  |

Runs: `results/harness/20261117T100637Z-v99e-a6d6/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,306 MB at failure |  |  |  |  |
| F64 | 1M | 2 | refreshed | 22,850 (22,822 to 22,877) | 22,734 (22,714 to 22,754) | 17.8 (17.3 to 18.2) min | 460 MB |
| PPU | 1M | 2 | refreshed | 22,008 (20,979 to 23,036) | 21,912 (20,890 to 22,935) | 16.1 (9.7 to 22.4) min | 460 MB |
| Pro | 1M | 1 | refreshed |  |  | 15.7 min |  |
