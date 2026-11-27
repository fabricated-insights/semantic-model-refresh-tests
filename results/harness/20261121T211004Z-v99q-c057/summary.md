# Harness run 20261121T211004Z-v99q-c057

- Task: refresh
- Variant: v99q-customer-stats
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 7e5ffb1d-bb9c-4065-95fe-9e8a5bc7df01
- Refresh parallelism requested: 6

## F64-NE-api

- Result: **failed** (resource governance)
- Peak 4,915 MB, Power Query 30,615 MB, duration 0 min, CPU 1 s, rows 1, model n/a (no size)
- Refresh request ef030da0-dba7-4f08-9cd9-a1ef45903ec6, 2026-11-21T21:14:51.627 to 2026-11-21T21:14:56.003, workspace at ?, DataTag read back data-10m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v99q-customer-stats on F64-NE-api data-10m-v1.
- Against v00-baseline on F64-NE-api data-10m-v1 (2026-11-21T17:50:16Z): peak 4,915 MB vs 1,092 MB (+3,823 MB), Power Query 30,615 MB vs 604 MB, model n/a vs 783 MB.
- Model size in memory when the full refresh started: 127 MB. The refresh may use the SKU maximum minus this: 25,473 MB on F64-NE-api.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 2,939 MB: OVER (167%); F16 4,993 MB: fits (98%); F32 10,113 MB: fits (49%); F64 25,473 MB: fits (19%); PPU 102,273 MB: fits (5%); F2-csv 2,939 MB: OVER (167%); F2-sql 2,939 MB: OVER (167%); F64-NE 25,473 MB: fits (19%); F64-NE-csv 25,473 MB: fits (19%); F64-NE-api 25,473 MB: fits (19%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25709 MB, memory limit 25444 MB, database size before command execution 155 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25709 MB, memory limit 25444 MB, database size before command execution 155 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25709 MB, memory limit 25444 MB, database size before command execution 155 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25709 MB, memory limit 25444 MB, database size before command execution 155 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25709 MB, memory limit 25444 MB, database size before command execution 155 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
The operation was canceled.. The exception was raised by the IDbCommand interface.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory 25709 MB, memory limit 25444 MB, database size before command execution 155 MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
Resource Governance: This operation was canceled because there wasn't enough memory to finish running it. Either reduce the memory footprint of your dataset by doing things such as limiting the amount of imported data, or if using Power BI Premium, increase the memory of the Premium capacity where this dataset is hosted. More details: consumed memory  MB, memory limit  MB, database size before command execution  MB. See https://go.microsoft.com/fwlink/?linkid=2159753 to learn more.
```

Slowest steps:

```
                                                                                                       Object OperationDetailName  DurationSec  CpuSec  Rows
DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f.DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f      TabularRefresh          0.1     0.0     0
DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f.DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f            ReadData          0.0     0.0     1
DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f.DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f            VertiPaq          0.0     0.0     0
DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f.DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f     CompressSegment          0.0     0.0     0
DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f.DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f   AnalyzeEncodeData          0.0     0.0     0
DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f.DateTableTemplate_bda775d5-d7fb-4133-ac68-c3454dbd392f             Process          0.0     0.0     0
                                                                                                                         Rollback          0.0     0.0     0
```

**Screenshot: the refresh error of v99q-customer-stats on F64-NE-api in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-ne-api-v99q-customer-stats-resource-governance.png**

## Log

```
2026-11-21T21:12:32Z run 20261121T211004Z-v99q-c057: variant=v99q-customer-stats data_tag=data-10m-v1 source_type=sql targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-21T21:12:36Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-21T21:12:55Z F64-NE-api: updated v99q-customer-stats from GitHub 3da515c with DataTag data-10m-v1, SourceType sql (17 files)
2026-11-21T21:14:26Z F64-NE-api: v99q-customer-stats is 24ce3bd1-f437-468e-b75f-65f35bd91c65, DataTag reads back data-10m-v1, SourceType sql
2026-11-21T21:14:27Z F64-NE-api: data sources set up (GitHub anonymous, SQL bound to the shared connection)
2026-11-21T21:14:51Z F64-NE-api: model size in memory before the refresh: 127.3 MB
2026-11-21T21:14:51Z F64-NE-api: refresh started, request ef030da0-dba7-4f08-9cd9-a1ef45903ec6
2026-11-21T21:15:02Z F64-NE-api: refresh failed (Failed) resource governance
2026-11-21T21:15:02Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-21T21:16:36Z F64-NE-api: ExecutionMetrics event found
```
