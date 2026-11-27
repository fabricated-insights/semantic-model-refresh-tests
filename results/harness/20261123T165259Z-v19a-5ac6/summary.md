# Harness run 20261123T165259Z-v19a-5ac6

- Task: refresh
- Variant: v19a-rfm-only
- Data tag: data-1m-v1
- Targets: F64
- Expected commit: {"main": "a5063baae01260c9db663fcb098d859cf2aadd03"}
- Notebook run: cf619743-24e9-4085-a6ad-fb7da69429bf
- Refresh parallelism requested: 1

## F64

- Result: **failed** (M evaluation memory limit)
- Peak 3,426 MB, Power Query 3,421 MB, duration 8 min, CPU 407 s, rows 100,450, model 0 MB (Backup step in SemanticModelLogs)
- Refresh request 453a286c-647a-4fd5-8c14-6cb84d5a3a2d, 2026-11-23T16:54:04.03 to 2026-11-23T17:01:47.737, workspace at a5063ba, DataTag read back data-1m-v1
- Numbers from: SemanticModelLogs ExecutionMetrics
- No earlier harness run of v19a-rfm-only on F64 data-1m-v1.
- No v00-baseline harness run with a measured peak on F64 data-1m-v1 to compare with.
- Model size in memory when the full refresh started: 0 MB. The refresh may use the SKU maximum minus this: 25,600 MB on F64.
- Measured peak against the command limit (SKU maximum minus the size before) of each SKU, if the model held the same data there: F2 3,066 MB: OVER (112%); F16 5,120 MB: fits (67%); F32 10,240 MB: fits (33%); F64 25,600 MB: fits (13%); PPU 102,400 MB: fits (3%); F2-csv 3,066 MB: OVER (112%); F2-sql 3,066 MB: OVER (112%); F64-NE 25,600 MB: fits (13%); F64-NE-csv 25,600 MB: fits (13%); F64-NE-api 25,600 MB: fits (13%). This assumes the peak, like 'consumed memory' in the errors, does not include the model already in memory; not verified.

Error text:

```
Retry attempts for failures while executing the refresh exceeded the retry limit set on the request.
The M evaluation exceeded the memory limit. To address the issue consider optimizing the M expressions, reducing the concurrency of operations that are memory intensive or upgrading to increase the available memory. Container exited unexpectedly with code 0x0000DEAD. PID: 15572.
Used features: Odbc.DataSource/SnowflakeODBC_sb64.dll/3.3.3.1010/Snowflake/10.42.104.;Container exited unexpectedly with code 0x0000DEAD. PID: 15572.
Used features: Odbc.DataSource/SnowflakeODBC_sb64.dll/3.3.3.1010/Snowflake/10.42.104.
Container exited unexpectedly with code 0x0000DEAD. PID: 15572.
Used features: Odbc.DataSource/SnowflakeODBC_sb64.dll/3.3.3.1010/Snowflake/10.42.104.
Container exited unexpectedly with code 0x0000DEAD. PID: 15572..
```

Steps running or failed when it stopped:

```
                         Object OperationDetailName                        Began Ended EndStatus
PQ Customer RFM.PQ Customer RFM      TabularRefresh 2026-11-23T16:54:08.8713415Z  None          
PQ Customer RFM.PQ Customer RFM          ExecuteSql 2026-11-23T16:54:08.8885314Z  None          
```

Slowest steps:

```
                                                                  Object           OperationDetailName  DurationSec  CpuSec   Rows
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be                TabularRefresh          1.1     0.3      0
                                                                                                Commit          0.8     0.0      0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be                    ExecuteSql          0.6     0.0      0
                                    b14b149e-b062-4128-955f-42f5effa6126                        Backup          0.5     0.0 428082
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be                      ReadData          0.3     0.2 100450
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be                       Process          0.3     0.3      0
                                                                                              Rollback          0.0     0.0      0
                                    b14b149e-b062-4128-955f-42f5effa6126          TabularSequencePoint          0.0     0.0      0
                                    b14b149e-b062-4128-955f-42f5effa6126                 TabularCommit          0.0     0.0      0
                                    b14b149e-b062-4128-955f-42f5effa6126 MetadataTraversalDuringBackup          0.0     0.0      0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be                      VertiPaq          0.0     0.0      0
Currency Exchange.Currency Exchange-84d00514-3ac1-4a6c-a61b-f2bed7b860be               CompressSegment          0.0     0.0      0
```

**Screenshot: the refresh error of v19a-rfm-only on F64 in the service (semantic model > Refresh history > error details), saved as docs/screenshots/f64-v19a-rfm-only-m-evaluation-memory.png**

## Log

```
2026-11-23T16:53:33Z run 20261123T165259Z-v19a-5ac6: variant=v19a-rfm-only data_tag=data-1m-v1 source_type=parquet targets=['F64'] expected_commit={"main": "a5063baae01260c9db663fcb098d859cf2aadd03"} pipeline_run=5ac6445b-24ed-4ef2-ad98-02bb93056732
2026-11-23T16:53:42Z F64: workspace already at a5063baae01260c9db663fcb098d859cf2aadd03
2026-11-23T16:53:45Z F64: v19a-rfm-only is b14b149e-b062-4128-955f-42f5effa6126, DataTag reads back data-1m-v1, SourceType parquet
2026-11-23T16:54:03Z F64: model size in memory before the refresh: 0.0 MB
2026-11-23T16:54:04Z F64: refresh started, request 453a286c-647a-4fd5-8c14-6cb84d5a3a2d
2026-11-23T17:02:15Z F64: refresh failed (Failed) M evaluation memory limit
2026-11-23T17:02:15Z F64: monitoring database Monitoring KQL database
2026-11-23T17:04:52Z F64: ExecutionMetrics event found
```
