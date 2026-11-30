# v18-pq-10m-summary

The baseline plus one small table that is aggregated in Power Query from a much larger source.

## What changed vs baseline

- New not-loaded query `stg Sales 10M`: reads the full `sales.parquet` of the 10M release (23.5M rows, 443 MB file) and keeps four columns.
- New loaded table `Store Year Summary`: a Group By of `stg Sales 10M` by store and year. 590 rows (65 stores, 10 years), counted in the refreshed model.
- New parameter `SummaryDataTag` (default `data-10m-v1`) picks the release for this query only. The star schema still loads `DataTag` (1M by default).
- `fnLoadParquet` takes an optional second argument for the release tag. The base URL is still the static literal.

## Hypothesis

A common belief is that only what you load costs memory: "the query isn't loaded and the table has 590 rows, so it is cheap". But the source is not foldable, so Power Query has to download the whole file, decode it and group every row during the refresh.

The v99 diagnostic runs suggest that Power Query memory counts against the semantic model's memory limit: both 25 GB failures were cancelled as "Data source error" while data was still being read. This variant tests that with a realistic pattern instead of `Table.Buffer`.

## Expected effect

- Model size: same as baseline. The new table adds a few KB.
- Peak refresh memory: if Power Query memory counts, well above baseline (the 443 MB file is held in memory by `Binary.Buffer`, plus the grouping). If it does not count, about the same as baseline.
- Duration and CU: clearly higher than baseline, mostly download and Power Query CPU.

## How to read the result

- Compare `approximatePeakMemConsumptionKB` and `mEnginePeakMemoryKB` with the baseline run.
- If it fails on F2 while the baseline refreshes there, a table of 590 rows is enough to push a model off the smallest capacity.
- Setting `SummaryDataTag` to `data-1m-v1` gives the same model on a 10 times smaller source, which shows how the cost scales.

## Results

| Capacity | Data | Result | Peak memory | Duration | CU |
|---|---|---|---|---|---|
| F64 | star 1M, summary 10M | refreshed | not read yet | not read yet | not read yet |
| F2 | star 1M, summary 10M | refreshed | not read yet | not read yet | not read yet |

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M, 10M in Power Query | refreshed | 1,519 | 1,380 | 2.0 min | 73 MB | 92.7 MB |
| Pro | 1M, 10M in Power Query | refreshed |  |  | 1.6 min |  |  |

Runs: `results/harness/20261117T092158Z-v18-b144/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | refreshed |  |  | 1.5 min | 93 MB |
| F64 | 1M | 3 | refreshed | 1,583 (1,524 to 1,796) | 1,445 (1,388 to 1,522) | 0.9 (0.8 to 1.4) min | 93 MB |
| PPU | 1M | 3 | refreshed | 1,920 (1,834 to 2,064) | 1,667 (1,624 to 1,789) | 1.6 (1.4 to 1.8) min | 93 MB |
| Pro | 1M | 3 | refreshed |  |  | 1.3 (1.2 to 1.4) min |  |
| F64 | 10M | 3 | refreshed | 3,089 (2,946 to 3,290) | 2,812 (2,702 to 2,954) | 9.3 (9.3 to 10.3) min | 700 MB |
| PPU | 10M | 3 | refreshed | 3,200 (2,598 to 3,677) | 3,000 (2,517 to 3,098) | 9.9 (9.7 to 11.7) min | 700 MB |
| Pro | 10M | 1 | refreshed |  |  | 7.4 min |  |

## Data source (F64-NE, 2026-11-20 to 23)

The same model refreshed from other sources through the `SourceType` parameter, all on one capacity, F64-NE (finding 13 in `docs/lab-findings.md`). Parquet is the source of every other result in this README.

| Source | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| SQL | 1M | 3 | refreshed | 1,436 (587 to 3,633) | 1,411 (569 to 3,605) | 1.3 (1.2 to 1.8) min | 93 MB |
| Parquet | 10M | 3 | refreshed | 3,487 (3,301 to 3,663) | 2,900 (2,714 to 3,080) | 9.3 (9.1 to 10.2) min | 700 MB |
| CSV | 10M | 3 | refreshed | 1,775 (1,085 to 4,020) | 1,763 (430 to 3,996) | 19.6 (19.3 to 23.7) min | 700 MB |
| SQL | 10M | 3 | refreshed | 1,095 (1,095 to 1,952) | 904 (901 to 1,946) | 11.7 (11.2 to 13.9) min | 708 (705 to 710) MB |
| SQL on F2 | 1M | 1 | refreshed |  |  | 1.8 min |  |
