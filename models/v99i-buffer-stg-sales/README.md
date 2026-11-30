# v99i-buffer-stg-sales

Diagnostic run I for v99-kitchen-sink. It is v99g plus `Table.Buffer` at the end of `stg Sales` only.

## Why this run

v99h (v99g plus `Table.Buffer` in both `stg Sales` and `stg Customer`) failed on F64, while v99g refreshed. Runs I and J split the two buffers to find which one causes it.

`stg Sales` (2.35M rows, every column text) is referenced by `Sales`, `Sales Flat` and `Customer Stats`. If each of them evaluates its own buffered copy, that is three full copies of the fact table held as text at the same time.

## Results so far (F64)

| Run | What it adds | F64 |
|---|---|---|
| v99 | everything | failed, cancelled at 25,599 MB |
| v99a | v99 without calculated tables, flat table, staging buffers, unused query | refreshed |
| v99d first version | v99a plus `Sales Flat`, staging buffers, unused query | failed, cancelled at 25,598 MB |
| v99d | v99a plus unused query | refreshed (3 times) |
| v99e | v99d plus `Sales Flat` loaded | refreshed |
| v99f | v99e plus `Sales Summary`, `Product Date Grid`, `Calendar Auto` | refreshed |
| v99g | v99f plus `Sales Copy`, one copy | refreshed |
| v99h | v99g plus `Table.Buffer` in `stg Sales` and `stg Customer` | failed, cancelled at 25,603 MB |
| v99i | v99g plus `Table.Buffer` in `stg Sales` only | failed, cancelled at 25,604 MB |
| v99j | v99g plus `Table.Buffer` in `stg Customer` only | refreshed |

## Premium Per User (100 GB per model)

Refreshed on 2026-11-11, 1M data, measured with an XMLA trace (harness run `20261111T090350Z-v99i-1beb`): peak 23,893 MB, Power Query 23,700 MB, 20 min, 38,422,496 rows, model 534 MB. For comparison, v99g (the same model without the staging buffers) peaked at 23,025 MB on F64. Premium Per User runs on shared hardware, so this is recorded as its own capacity, PPU. The peak is below F64's 25 GB limit, yet this model was cancelled on F64 at 25,604 MB. With one run on each, the lab cannot tell whether the peak differs between the two platforms or varies between runs by more than the 1.7 GB of headroom.

## How to read the result

- If I fails, buffering the shared fact staging query is enough on its own. The cost scales with the size of the fact table and the number of queries that reference it.
- If I and J both refresh, only the combination fails.
- `approximatePeakMemConsumptionKB` and `mEnginePeakMemoryKB` from the ExecutionMetrics event show whether the memory sits in the semantic model engine or in the Power Query engine.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 25,651 | 25,492 | 34 min | 536 MB | 662.8 MB |
| Pro | 1M | refreshed |  |  | 29 min |  |  |

Runs: `results/harness/20261118T092223Z-v99i-b094/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,463 MB at failure |  |  |  |  |
| F64 | 1M | 1 | failed, memory limit; consumed 25,595 MB at failure |  |  |  |  |
| PPU | 1M | 3 | refreshed | 25,773 (25,740 to 26,051) | 25,653 (25,600 to 25,862) | 31.3 (21.2 to 42.3) min | 661 MB |
| Pro | 1M | 1 | refreshed |  |  | 15.3 min |  |

## Parallelism (2026-11-23 to 24)

Enhanced refresh with `maxParallelism` 1, 2 and 6 (every earlier run used 6). F64 queue `5ac6445b`, 3 runs per setting, spread over three rounds; F2 queue `443bc500`, one run per setting, from an empty model; PPU queue `c166545c` (2026-11-24 to 25), 3 runs per setting. Medians, with the range.

| Capacity | Parallelism | Runs | Result | Peak MB | Power Query MB | Duration |
|---|---|---|---|---|---|---|
| F64 | 1 | 3 | refreshed | 13,471 (11,031 to 13,514) | 13,135 (10,667 to 13,151) | 65.7 (58.0 to 68.5) min |
| F64 | 2 | 3 | refreshed | 24,175 (24,174 to 24,176) | 23,743 (23,707 to 23,835) | 36.5 (35.8 to 43.9) min |
| F64 | 6 | 3 | failed, memory limit; consumed 24,888 to 24,902 MB at failure (limit 24,888 to 24,891 MB, 708 to 711 MB model loaded) | | | |
| PPU | 1 | 3 | refreshed; no peak (the trace session expired before the harness read it) | | | 66.4 (59.2 to 74.1) min |
| PPU | 2 | 3 | refreshed | 20,596 (19,838 to 21,353), 2 runs with a peak | 20,188 (19,550 to 20,827) | 43.1 (34.9 to 48.1) min |
| PPU | 6 | 3 | refreshed | 25,855 (25,736 to 25,889) | 25,662 (25,586 to 25,752) | 37.9 (20.6 to 39.9) min |

The setting decides the result on F64. At 6 it fails at the limit, as in every earlier F64 run. At 2 it refreshes at 94 percent of the limit; at 1 at about half of it. The three queries that reference the buffered Sales staging query each hold a copy of it while they run; at 1 they do not overlap. Refreshing at 1 took about 66 minutes against about 37 at 2.

On PPU the result does not depend on the setting (100 GB per model), and the peaks agree with F64: 25,855 MB at 6, about 20.6 GB at 2. The runs at 1 take about an hour on PPU, and the XMLA trace session expired before the harness read the numbers, so PPU has no peak at 1.
