# Harness run 20261121T152319Z-v20-52ac

- Task: refresh
- Variant: v20-pq-sort
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: b7ecc3f3-8a61-4378-b849-014486c11292
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: OperationException: The '<eupi>F3446806-7F12-4424-89E6-D97F0F5B4261</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: ad582385-e0ae-47ac-93f9-61135362f231
Date (UTC): 11/21/2026 5:25:24 PM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObject obj, ImpactDetailCollection impact, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.Core.Server.Delete(IMajorObject obj, ImpactDetailCollection impactResult, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.MajorObject.DropPrivate(DropOptions options, XmlaWarningCollection warnings, ImpactDetailCollection impactResult, Boolean analyzeImpactOnly)
   at Microsoft.AnalysisServices.MajorObject.Drop(DropOptions options)
   at Microsoft.Fabric.SemanticLink.TraceCollector.Drop()
   at System.RuntimeMethodHandle.InvokeMethod(Object target, Void** arguments, Signature sig, Boolean isConstructor)
   at System.Reflection.MethodBaseInvoker.InvokeWithNoArgs(Object obj, BindingFlags invokeAttr)

Traceback (most recent call last):
  File "/tmp/ipykernel_5707/2204750870.py", line 80, in <module>
    ref, logs = traced_refresh(cap, dataset_id)
                ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/tmp/ipykernel_5707/3657604205.py", line 169, in traced_refresh
    with trace:
         ^^^^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/fabric/_trace/_trace.py", line 67, in __exit__
    self.drop()
    ~~~~~~~~~^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/fabric/_trace/_trace.py", line 232, in drop
    self._trace_collector.Drop()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~^^
Microsoft.AnalysisServices.OperationException: The '<eupi>F3446806-7F12-4424-89E6-D97F0F5B4261</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: ad582385-e0ae-47ac-93f9-61135362f231
Date (UTC): 11/21/2026 5:25:24 PM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObject obj, ImpactDetailCollection impact, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.Core.Server.Delete(IMajorObject obj, ImpactDetailCollection impactResult, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.MajorObject.DropPrivate(DropOptions options, XmlaWarningCollection warnings, ImpactDetailCollection impactResult, Boolean analyzeImpactOnly)
   at Microsoft.AnalysisServices.MajorObject.Drop(DropOptions options)
   at Microsoft.Fabric.SemanticLink.TraceCollector.Drop()
   at System.RuntimeMethodHandle.InvokeMethod(Object target, Void** arguments, Signature sig, Boolean isConstructor)
   at System.Reflection.MethodBaseInvoker.InvokeWithNoArgs(Object obj, BindingFlags invokeAttr)

```

## Log

```
2026-11-21T15:23:53Z run 20261121T152319Z-v20-52ac: variant=v20-pq-sort data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T15:24:02Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T15:24:03Z PPU: v20-pq-sort is 6507a4e8-9e64-476c-92dd-186299e9d72f, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T15:24:22Z PPU: model size in memory before the refresh: 719.9 MB
2026-11-21T15:24:25Z PPU: trace started (full)
2026-11-21T15:24:25Z PPU: refresh started, request 74745f09-2e01-4172-8ee7-16996fc91b2a
2026-11-21T17:24:54Z PPU: refresh polltimeout (PollTimeout) other
2026-11-21T17:25:24Z STOPPED: OperationException: The '<eupi>F3446806-7F12-4424-89E6-D97F0F5B4261</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: ad582385-e0ae-47ac-93f9-61135362f231
Date (UTC): 11/21/2026 5:25:24 PM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObj
```
