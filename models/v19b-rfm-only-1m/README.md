# v19b-rfm-only-1m

v19a-rfm-only with `HeavyDataTag` set to `data-1m-v1`: `PQ Customer RFM` alone, grouping and ranking the 2.35M sales lines and about 105K customers of the 1M data instead of 23.7M lines and 1.68M customers. Everything else is as in v19a, including `DataTag` `data-1m-v1` for the star schema.

## Why

A scaling point for v19a: how much Power Query memory RFM needs at a tenth of the rows, measured the same way. See `models/v19a-rfm-only/README.md`.

## Results

F64 queue `5ac6445b` (2026-11-23 to 24) and PPU queue `c166545c` (2026-11-24 to 25), 3 runs per setting.

| Capacity | Parallelism | Runs | Result | Peak MB | Power Query MB | Duration |
|---|---|---|---|---|---|---|
| F64 | 1 | 3 | refreshed | 500 (470 to 577) | 333 (328 to 486) | 1.2 (1.2 to 2.4) min |
| F64 | 2 | 3 | refreshed | 845 (791 to 894) | 617 (592 to 623) | 0.6 (0.6 to 1.4) min |
| F64 | 6 | 3 | refreshed | 866 (826 to 1,029) | 676 (548 to 749) | 0.6 (0.6 to 1.3) min |
| PPU | 1 | 3 | refreshed | 523 (508 to 530) | 444 (330 to 510) | 2.3 (2.1 to 2.5) min |
| PPU | 2 | 3 | refreshed | 886 (794 to 1,033) | 672 (564 to 888) | 1.3 (1.2 to 1.6) min |
| PPU | 6 | 3 | refreshed | 936 (876 to 1,029) | 850 (762 to 858) | 1.4 (1.2 to 1.5) min |

On 1M the RFM query refreshes everywhere, at well under 1 GB. On 10M (v19a) it fails in every run.
