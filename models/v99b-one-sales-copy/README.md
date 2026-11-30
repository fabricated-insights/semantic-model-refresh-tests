# v99b-one-sales-copy

Diagnostic run B for v99-kitchen-sink.

v99 failed on F64: the refresh was cancelled at 25,599 MB against a 25,593 MB limit. Runs A, B and C split v99 into parts so each part's peak refresh memory can be measured on F64.

## What changed vs v99

Run A plus one full copy of Sales (Sales Copy with CopyCount = 1). Product Date Grid is empty.

| Knob | v99 | This run |
|---|---|---|
| `CopyCount` in `tables/Sales Copy.tmdl` | 2 | 1 |
| `FirstYear` in `tables/Product Date Grid.tmdl` | 2016 | 2099 |

A knob of 0 copies or a first year of 2099 leaves the table in the model with zero rows. The model structure is otherwise identical to v99.

## How to read the result

- Peak of B minus peak of A: the cost of one Sales copy.
- Peak of C minus peak of A: the cost of the 10.1M row crossjoin.
- If A fails on F64 by itself, the main cost is somewhere else in v99.

Same Desktop steps as v99 before publishing: refresh once so the calculated tables get their columns, and toggle auto date/time off and on.

## PPU and Pro, full pass (2026-11-16 to 18)

Every model was refreshed on Premium Per User (PPU) and on a Pro workspace in one pass, through the harness, with the data in its committed files. PPU numbers are from an XMLA trace of the refresh. Pro gives only the result and the duration: it has no XMLA endpoint and no workspace monitoring.

| Capacity | Data | Result | Peak MB | Power Query MB | Duration | Model size | In memory after refresh |
|---|---|---|---|---|---|---|---|
| PPU | 1M | refreshed | 25,684 | 25,591 | 23 min | 517 MB | 640.6 MB |
| Pro | 1M | refreshed |  |  | 16 min |  |  |

Runs: `results/harness/20261117T174715Z-v99b-b75f/`.

## F2 and F64 gap pass (2026-11-18)

Failed on F64 after 5.3 min (resource governance), at a peak of 25,592 MB, of which Power Query 25,524 MB, against the limit of 25,592 MB. "Retry attempts for failures while executing the refresh exceeded the retry limit set on the request." On PPU the same model refreshed with a peak just above the F64 limit, so the F64 failure is what that peak predicts.

Run: `results/harness/20261118T134858Z-v99b-c934/`.

## Repeat pass (2026-11-19 to 23)

Every model was refreshed three times on F64 and PPU, one to three times on Pro and once on F2, from a Fabric pipeline, round robin, so the runs of one model are hours apart (finding 12 in `docs/lab-findings.md`). Peak, Power Query, duration and size are the median, with the range of the runs in brackets. Pro gives only the result and the duration. Runs that failed on a privacy level setting of the shared GitHub credential were rerun and are left out.

| Capacity | Data | Runs | Result | Peak MB | Power Query MB | Duration | In memory after refresh |
|---|---|---|---|---|---|---|---|
| F2 | 1M | 1 | failed, memory limit; consumed 3,531 MB at failure |  |  |  |  |
| F64 | 1M | 1 | failed, memory limit; consumed 25,609 MB at failure |  |  |  |  |
| PPU | 1M | 3 | refreshed | 26,080 (25,840 to 26,194) | 25,954 (25,756 to 26,033) | 25.4 (15.7 to 32.0) min | 643 (641 to 643) MB |
| Pro | 1M | 1 | refreshed |  |  | 23.6 min |  |
